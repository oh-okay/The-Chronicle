"""
FastAPI application for The Chronicle backend.
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import logging

from backend.config import API_HOST, API_PORT, WORLD_TICK_INTERVAL, FRONTEND_URL
from backend.database import init_db, get_session, seed_initial_data
from backend.models import Article, WorldState, Faction, WorldEvent
from backend.simulation import WorldSimulation
from backend.news_generator import NewsGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="The Chronicle API",
    description="Backend API for The Chronicle fantasy newspaper",
    version="1.0.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database and simulation
engine = init_db()
simulation = WorldSimulation(seed=42, initial_year=1000)
news_generator = NewsGenerator()

# Scheduler for world ticks
scheduler = BackgroundScheduler()


def get_db():
    """Dependency to get database session."""
    db = get_session(engine)
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
async def startup_event():
    """Initialize the world and start the scheduler."""
    db = get_session(engine)
    
    # Seed initial data if needed
    seed_initial_data(db)
    
    # Start the scheduler
    scheduler.add_job(
        world_tick,
        "interval",
        seconds=WORLD_TICK_INTERVAL,
        id="world_tick",
    )
    scheduler.start()
    
    logger.info("The Chronicle API started successfully")
    db.close()


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown the scheduler."""
    scheduler.shutdown()
    logger.info("The Chronicle API shut down")


def world_tick():
    """Execute a world tick and generate news."""
    db = get_session(engine)
    try:
        # Get current world state
        world_state = db.query(WorldState).first()
        if not world_state:
            return
        
        # Advance simulation
        tick_result = simulation.advance_tick()
        
        # Update world state
        world_state.current_tick = tick_result["tick"]
        world_state.current_year = tick_result["year"]
        world_state.current_season = tick_result["season"]
        world_state.last_tick_at = datetime.utcnow()
        
        # Process events and generate articles
        for event in tick_result["events"]:
            # Create world event record
            world_event = WorldEvent(
                event_type=event["type"],
                description=event.get("description", ""),
                severity=event.get("severity", 0.5),
                tick=tick_result["tick"],
            )
            db.add(world_event)
            db.flush()
            
            # Generate article for this event
            factions = db.query(Faction).all()
            for faction in factions:
                # Each faction gets a potentially biased version
                article_data = news_generator.generate_article(
                    event,
                    faction=faction,
                    tick=tick_result["tick"],
                    year=tick_result["year"],
                )
                
                article = Article(
                    title=article_data["title"],
                    headline=article_data["headline"],
                    content=article_data["content"],
                    category=article_data["category"],
                    author=article_data["author"],
                    faction_bias=article_data["faction_bias"],
                    world_event_id=world_event.id,
                    tick=tick_result["tick"],
                    is_featured=article_data["is_featured"],
                )
                db.add(article)
        
        db.commit()
        logger.info(f"World tick {tick_result['tick']} completed. Year {tick_result['year']}, {tick_result['season']}")
        
    except Exception as e:
        logger.error(f"Error during world tick: {e}")
        db.rollback()
    finally:
        db.close()


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "The Chronicle API",
        "version": "1.0.0",
        "description": "Backend for The Chronicle fantasy newspaper",
    }


@app.get("/api/world/state")
async def get_world_state(db: Session = Depends(get_db)):
    """Get the current world state."""
    world_state = db.query(WorldState).first()
    if not world_state:
        raise HTTPException(status_code=404, detail="World state not found")
    
    return {
        "tick": world_state.current_tick,
        "year": world_state.current_year,
        "season": world_state.current_season,
        "last_tick": world_state.last_tick_at.isoformat(),
    }


@app.get("/api/factions")
async def get_factions(db: Session = Depends(get_db)):
    """Get all factions."""
    factions = db.query(Faction).all()
    return [
        {
            "id": f.id,
            "name": f.name,
            "government_type": f.government_type,
            "color": f.color,
            "religion": f.religion,
            "description": f.description,
            "stability": f.stability,
            "military_strength": f.military_strength,
            "economic_power": f.economic_power,
            "population": f.population,
            "treasury": f.treasury,
        }
        for f in factions
    ]


@app.get("/api/factions/{faction_id}")
async def get_faction(faction_id: int, db: Session = Depends(get_db)):
    """Get a specific faction."""
    faction = db.query(Faction).filter(Faction.id == faction_id).first()
    if not faction:
        raise HTTPException(status_code=404, detail="Faction not found")
    
    return {
        "id": faction.id,
        "name": faction.name,
        "government_type": faction.government_type,
        "color": faction.color,
        "religion": faction.religion,
        "description": faction.description,
        "stability": faction.stability,
        "military_strength": faction.military_strength,
        "economic_power": faction.economic_power,
        "population": faction.population,
        "treasury": faction.treasury,
        "rulers": [
            {
                "id": r.id,
                "name": r.name,
                "title": r.title,
                "age": r.age,
                "popularity": r.popularity,
                "is_alive": r.is_alive,
            }
            for r in faction.rulers
        ],
        "cities": [
            {
                "id": c.id,
                "name": c.name,
                "population": c.population,
                "is_capital": c.is_capital,
            }
            for c in faction.cities
        ],
    }


@app.get("/api/articles")
async def get_articles(
    limit: int = 20,
    offset: int = 0,
    category: str = None,
    db: Session = Depends(get_db),
):
    """Get recent articles."""
    query = db.query(Article).order_by(Article.published_at.desc())
    
    if category:
        query = query.filter(Article.category == category)
    
    total = query.count()
    articles = query.offset(offset).limit(limit).all()
    
    return {
        "total": total,
        "articles": [
            {
                "id": a.id,
                "title": a.title,
                "headline": a.headline,
                "content": a.content,
                "category": a.category,
                "author": a.author,
                "faction_bias": a.faction_bias,
                "is_featured": a.is_featured,
                "published_at": a.published_at.isoformat(),
                "tick": a.tick,
            }
            for a in articles
        ],
    }


@app.get("/api/articles/{article_id}")
async def get_article(article_id: int, db: Session = Depends(get_db)):
    """Get a specific article."""
    article = db.query(Article).filter(Article.id == article_id).first()
    if not article:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Increment view count
    article.views += 1
    db.commit()
    
    return {
        "id": article.id,
        "title": article.title,
        "headline": article.headline,
        "content": article.content,
        "category": article.category,
        "author": article.author,
        "faction_bias": article.faction_bias,
        "is_featured": article.is_featured,
        "views": article.views,
        "published_at": article.published_at.isoformat(),
        "tick": article.tick,
    }


@app.get("/api/articles/category/{category}")
async def get_articles_by_category(
    category: str,
    limit: int = 10,
    db: Session = Depends(get_db),
):
    """Get articles by category."""
    articles = (
        db.query(Article)
        .filter(Article.category == category)
        .order_by(Article.published_at.desc())
        .limit(limit)
        .all()
    )
    
    return [
        {
            "id": a.id,
            "title": a.title,
            "headline": a.headline,
            "category": a.category,
            "author": a.author,
            "published_at": a.published_at.isoformat(),
        }
        for a in articles
    ]


@app.get("/api/events")
async def get_events(
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    """Get world events."""
    query = db.query(WorldEvent).order_by(WorldEvent.created_at.desc())
    total = query.count()
    events = query.offset(offset).limit(limit).all()
    
    return {
        "total": total,
        "events": [
            {
                "id": e.id,
                "type": e.event_type,
                "description": e.description,
                "severity": e.severity,
                "tick": e.tick,
                "created_at": e.created_at.isoformat(),
            }
            for e in events
        ],
    }


@app.post("/api/admin/tick")
async def manual_tick(db: Session = Depends(get_db)):
    """Manually trigger a world tick (for testing)."""
    world_tick()
    return {"status": "tick completed"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=API_HOST, port=API_PORT)
