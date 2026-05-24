"""
Database initialization and utilities for The Chronicle.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from backend.models import Base
from backend.config import DATABASE_URL


def get_database_url() -> str:
    """Get the database URL, handling both SQLite and other databases."""
    url = DATABASE_URL
    
    # Handle SQLite relative paths
    if url.startswith("sqlite:///"):
        db_path = url.replace("sqlite:///", "")
        if not db_path.startswith("/"):
            # Relative path - make it absolute
            db_path = os.path.join(os.path.dirname(__file__), "..", db_path)
        url = f"sqlite:///{db_path}"
    
    return url


def init_db():
    """Initialize the database with all tables."""
    url = get_database_url()
    
    # Use check_same_thread=False for SQLite to allow multi-threaded access
    if "sqlite" in url:
        engine = create_engine(
            url,
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
    else:
        engine = create_engine(url)
    
    Base.metadata.create_all(bind=engine)
    return engine


def get_session(engine) -> Session:
    """Get a new database session."""
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()


def seed_initial_data(session: Session):
    """Seed the database with initial world data."""
    from backend.models import Faction, Ruler, City, WorldState
    from datetime import datetime
    
    # Check if data already exists
    if session.query(Faction).count() > 0:
        return
    
    # Create initial factions
    factions_data = [
        {
            "name": "The Crimson Throne",
            "government_type": "monarchy",
            "color": "#8B0000",
            "religion": "The Eternal Light",
            "description": "An ancient kingdom built on military tradition and divine right.",
            "stability": 0.65,
            "military_strength": 0.75,
            "economic_power": 0.70,
            "population": 250000,
            "treasury": 75000.0,
        },
        {
            "name": "The Merchant Confederacy",
            "government_type": "republic",
            "color": "#FFD700",
            "religion": "The Coin's Blessing",
            "description": "A loose alliance of wealthy trading cities and merchant guilds.",
            "stability": 0.60,
            "military_strength": 0.45,
            "economic_power": 0.90,
            "population": 180000,
            "treasury": 120000.0,
        },
        {
            "name": "The Verdant Realm",
            "government_type": "theocracy",
            "color": "#228B22",
            "religion": "The Green Mother",
            "description": "A nature-worshipping civilization hidden in vast forests.",
            "stability": 0.70,
            "military_strength": 0.55,
            "economic_power": 0.50,
            "population": 120000,
            "treasury": 45000.0,
        },
        {
            "name": "The Iron Dominion",
            "government_type": "monarchy",
            "color": "#696969",
            "religion": "The Forge God",
            "description": "A militaristic empire focused on industry and conquest.",
            "stability": 0.55,
            "military_strength": 0.95,
            "economic_power": 0.65,
            "population": 300000,
            "treasury": 90000.0,
        },
        {
            "name": "The Twilight Syndicate",
            "government_type": "oligarchy",
            "color": "#4B0082",
            "religion": "The Shadow Pact",
            "description": "A secretive organization of nobles and dark practitioners.",
            "stability": 0.45,
            "military_strength": 0.60,
            "economic_power": 0.75,
            "population": 95000,
            "treasury": 85000.0,
        },
    ]
    
    factions = []
    for faction_data in factions_data:
        faction = Faction(**faction_data)
        session.add(faction)
        factions.append(faction)
    
    session.commit()
    
    # Create rulers for each faction
    ruler_names = [
        ("King Aldric", "The Crimson Throne"),
        ("Chancellor Mira", "The Merchant Confederacy"),
        ("High Priestess Celestine", "The Verdant Realm"),
        ("Emperor Vex", "The Iron Dominion"),
        ("Lord Thorne", "The Twilight Syndicate"),
    ]
    
    for name, faction_name in ruler_names:
        faction = session.query(Faction).filter_by(name=faction_name).first()
        if faction:
            ruler = Ruler(
                name=name,
                faction_id=faction.id,
                title="Ruler",
                age=45,
                personality={"aggressive": 0.5, "diplomatic": 0.5, "wise": 0.6},
                health=0.9,
                popularity=0.7,
                is_alive=True,
            )
            session.add(ruler)
    
    session.commit()
    
    # Create capital cities for each faction
    city_names = [
        ("Crimson Keep", "The Crimson Throne", True),
        ("Goldport", "The Merchant Confederacy", True),
        ("Silverwood", "The Verdant Realm", True),
        ("Ironforge", "The Iron Dominion", True),
        ("Shadowspire", "The Twilight Syndicate", True),
    ]
    
    for city_name, faction_name, is_capital in city_names:
        faction = session.query(Faction).filter_by(name=faction_name).first()
        if faction:
            city = City(
                name=city_name,
                faction_id=faction.id,
                population=50000,
                wealth=10000.0,
                stability=0.7,
                trade_value=5000.0,
                is_capital=is_capital,
            )
            session.add(city)
    
    session.commit()
    
    # Initialize world state
    world_state = WorldState(
        current_tick=0,
        current_year=1000,
        current_season="spring",
    )
    session.add(world_state)
    session.commit()
