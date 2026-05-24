# The Chronicle - Architecture Guide

## System Overview

The Chronicle is a three-tier application:

```
┌─────────────────────────────────────────────────────────┐
│                    FRONTEND (HTML/CSS/JS)               │
│  - Newspaper UI with fantasy aesthetic                  │
│  - Real-time article display                            │
│  - Faction status dashboard                             │
│  - Event timeline                                       │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTP/REST API
┌──────────────────────▼──────────────────────────────────┐
│              BACKEND (FastAPI + APScheduler)            │
│  - REST API endpoints                                   │
│  - World state management                               │
│  - Scheduled world ticks                                │
│  - News article generation                              │
└──────────────────────┬──────────────────────────────────┘
                       │ SQL
┌──────────────────────▼──────────────────────────────────┐
│           DATABASE (SQLite + SQLAlchemy)                │
│  - Factions, rulers, cities, armies                     │
│  - Trade routes and relationships                       │
│  - World events and articles                            │
│  - Simulation state                                     │
└─────────────────────────────────────────────────────────┘
```

## Component Architecture

### 1. World Simulation Engine (`backend/simulation.py`)

The core of The Chronicle. Manages world state progression and event generation.

**Key Classes:**
- `WorldSimulation` — Main simulation engine
- `SimulationContext` — Context for each tick

**Responsibilities:**
- Advance world by one tick per scheduled interval
- Generate probabilistic events
- Update year/season/tick counters
- Maintain deterministic state with seeding

**Event Generation Flow:**
```
advance_tick()
  ├─ Update tick/year/season
  ├─ Create SimulationContext
  ├─ Generate events (_generate_events)
  │  ├─ Roll probability for each event type
  │  ├─ Call specific event generator
  │  └─ Return event dict
  └─ Return tick result with all events
```

**Event Types & Probabilities:**
- Ruler Death (5%) — Impacts stability and military
- War Declaration (8%) — Major impact on all stats
- Plague (3%) — Affects population and stability
- Trade Collapse (6%) — Economic impact
- Election (4%) — Improves stability
- Assassination (4%) — Political instability
- Alliance Formed (7%) — Improves stability and military
- Economic Boom (5%) — Improves economy and population
- Crop Failure (4%) — Negative economic and population impact
- Discovery (3%) — Economic benefit
- Rebellion (4%) — Stability and military impact
- Religious Schism (2%) — Stability impact

### 2. News Generator (`backend/news_generator.py`)

Converts raw world events into believable newspaper articles.

**Key Classes:**
- `NewsGenerator` — Main article generation engine

**Responsibilities:**
- Select journalist with appropriate bias
- Generate contextual headlines
- Write multi-paragraph articles
- Apply faction-specific perspectives
- Categorize articles

**Journalist System:**
```python
{
    "name": "Journalist Name",
    "specialty": "topic",      # war, economy, politics, etc.
    "bias": "perspective",     # neutral, optimistic, cynical, etc.
    "style": "writing_style",  # analytical, poetic, direct, etc.
    "reliability": 0.8,        # 0.0 to 1.0
}
```

**Article Generation Flow:**
```
generate_article(event, faction)
  ├─ Select journalist
  ├─ Generate headline (_generate_headline)
  ├─ Generate content (_generate_content)
  │  ├─ Opening paragraph
  │  ├─ Details paragraph
  │  ├─ Reaction/analysis paragraph
  │  └─ Closing paragraph
  ├─ Categorize event (_categorize_event)
  └─ Return article dict
```

**Content Templates:**
- Event-specific headline templates
- Journalist bias-aware reaction templates
- Dynamic placeholder substitution

### 3. Database Models (`backend/models.py`)

SQLAlchemy ORM models representing the world.

**Core Tables:**

| Table | Purpose | Key Fields |
|-------|---------|-----------|
| Faction | Kingdoms and empires | name, government_type, stability, military_strength, economic_power, population, treasury |
| Ruler | Leaders | name, faction_id, title, age, personality, health, popularity, is_alive |
| City | Settlements | name, faction_id, population, wealth, stability, is_capital |
| Army | Military forces | name, faction_id, size, strength, morale, location |
| TradeRoute | Economic connections | faction_a_id, faction_b_id, value, is_active |
| WorldEvent | Simulated events | event_type, faction_id, ruler_id, city_id, description, impact, severity, tick |
| Article | Published articles | title, content, category, author, faction_bias, world_event_id, is_featured, views |
| WorldState | Simulation state | current_tick, current_year, current_season, last_tick_at |

**Relationships:**
```
Faction
  ├─ rulers (1:N)
  ├─ cities (1:N)
  ├─ armies (1:N)
  ├─ trade_routes (1:N)
  └─ events (1:N)

Ruler
  ├─ faction (N:1)
  └─ events (1:N)

City
  ├─ faction (N:1)
  └─ events (1:N)

Army
  ├─ faction (N:1)
  └─ events (1:N)

WorldEvent
  ├─ faction (N:1)
  ├─ ruler (N:1)
  ├─ city (N:1)
  └─ army (N:1)

Article
  └─ world_event (N:1)
```

### 4. FastAPI Backend (`backend/main.py`)

REST API server providing data access and control.

**Key Responsibilities:**
- Initialize database and simulation
- Start APScheduler for world ticks
- Provide REST endpoints
- Handle CORS for frontend
- Manage world tick execution

**Scheduler Integration:**
```python
scheduler = BackgroundScheduler()
scheduler.add_job(
    world_tick,
    "interval",
    seconds=WORLD_TICK_INTERVAL,
)
scheduler.start()
```

**World Tick Execution:**
```
world_tick()
  ├─ Get current world state
  ├─ Advance simulation
  ├─ For each event:
  │  ├─ Create WorldEvent record
  │  ├─ For each faction:
  │  │  ├─ Generate article
  │  │  └─ Create Article record
  │  └─ Commit to database
  └─ Update world state
```

### 5. Frontend Application (`frontend/`)

Single-page application with vanilla JavaScript.

**Architecture:**
```
index.html (structure)
  ├─ Masthead (title, tagline, world date)
  ├─ Navigation (section links)
  ├─ Main content (dynamic)
  ├─ Footer
  └─ Modal (article viewer)

styles.css (presentation)
  ├─ CSS variables (colors, fonts)
  ├─ Layout (grid, flexbox)
  ├─ Components (cards, buttons, etc.)
  └─ Responsive design

app.js (behavior)
  ├─ State management
  ├─ API communication
  ├─ Event listeners
  ├─ Rendering functions
  └─ Utility functions
```

**State Management:**
```javascript
const state = {
    currentSection: 'home',
    worldState: null,
    factions: [],
    articles: [],
    events: [],
    selectedArticle: null,
};
```

**Data Flow:**
```
Page Load
  ├─ Initialize event listeners
  ├─ Load initial data
  │  ├─ loadWorldState()
  │  ├─ loadFactions()
  │  ├─ loadArticles()
  │  └─ loadEvents()
  └─ Render homepage

User Navigation
  ├─ Click nav link
  ├─ navigateToSection()
  ├─ Fetch category data
  └─ Render section

Auto Refresh (10s interval)
  ├─ loadWorldState()
  ├─ loadArticles()
  ├─ loadEvents()
  └─ Render if on home
```

## Data Flow Diagram

### World Tick Cycle

```
┌─────────────────────────────────────────────┐
│  APScheduler triggers world_tick()          │
│  (every WORLD_TICK_INTERVAL seconds)        │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│  WorldSimulation.advance_tick()             │
│  - Increment tick counter                   │
│  - Update year/season                       │
│  - Generate probabilistic events            │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│  For each event:                            │
│  - Create WorldEvent record                 │
│  - NewsGenerator.generate_article()         │
│  - For each faction:                        │
│    - Create Article record (biased)         │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│  Update WorldState                          │
│  - current_tick                             │
│  - current_year                             │
│  - current_season                           │
│  - last_tick_at                             │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│  Frontend auto-refresh (10s)                │
│  - Fetch new articles                       │
│  - Update world date display                │
│  - Render new content                       │
└─────────────────────────────────────────────┘
```

### API Request/Response Flow

```
Frontend
  │
  ├─ GET /api/world/state
  │  └─ Returns: { tick, year, season, last_tick }
  │
  ├─ GET /api/factions
  │  └─ Returns: [{ id, name, stability, military_strength, ... }]
  │
  ├─ GET /api/factions/{id}
  │  └─ Returns: { id, name, rulers, cities, ... }
  │
  ├─ GET /api/articles
  │  └─ Returns: { total, articles: [...] }
  │
  ├─ GET /api/articles/{id}
  │  └─ Returns: { id, title, content, author, ... }
  │
  ├─ GET /api/articles/category/{category}
  │  └─ Returns: [{ id, title, headline, ... }]
  │
  ├─ GET /api/events
  │  └─ Returns: { total, events: [...] }
  │
  └─ POST /api/admin/tick (manual trigger)
     └─ Returns: { status: "tick completed" }
```

## Configuration & Environment

**Environment Variables:**
- `DATABASE_URL` — SQLite or PostgreSQL connection string
- `API_HOST` — Server bind address (default: 0.0.0.0)
- `API_PORT` — Server port (default: 8000)
- `DEBUG` — Debug mode (default: False)
- `WORLD_TICK_INTERVAL` — Seconds between ticks (default: 3600)
- `WORLD_SEED` — Random seed for reproducibility (default: 42)
- `INITIAL_YEAR` — Starting year (default: 1000)
- `FRONTEND_URL` — Frontend origin for CORS (default: *)

## Scaling Considerations

### Current Limitations
- **SQLite** — Single-writer limitation; suitable for dev/small deployments
- **In-process Scheduler** — APScheduler runs in same process
- **Single Instance** — No horizontal scaling

### Production Improvements
1. **Database** — Migrate to PostgreSQL
2. **Scheduler** — Use Celery + Redis for distributed tasks
3. **Caching** — Add Redis for article/faction caching
4. **API** — Use Gunicorn with multiple workers
5. **Frontend** — Serve from CDN, add service worker
6. **Monitoring** — Add logging, metrics, alerting

### Performance Optimization
- Add database indexes on frequently queried columns
- Cache faction data (changes infrequently)
- Paginate article listings
- Compress API responses
- Minify frontend assets

## Extension Points

### Adding New Event Types
1. Add generator method in `WorldSimulation`
2. Add templates in `NewsGenerator`
3. Add probability in `_generate_events()`
4. Create database migration if needed

### Adding New Journalist Types
1. Add to `_initialize_journalists()` in `NewsGenerator`
2. Define bias and specialty
3. Add reaction templates

### Adding New Factions
1. Add to `seed_initial_data()` in `database.py`
2. Create rulers and cities
3. Define government type and religion

### Adding New API Endpoints
1. Define route in `backend/main.py`
2. Add database query
3. Return JSON response
4. Update frontend to consume

## Security Considerations

### Current Implementation
- CORS allows all origins (development)
- No authentication/authorization
- No input validation
- No rate limiting

### Production Requirements
- Implement JWT authentication
- Add role-based access control
- Validate all inputs
- Add rate limiting
- Use HTTPS
- Sanitize database inputs
- Add CSRF protection

## Testing Strategy

### Unit Tests
- Simulation event generation
- News article generation
- Database operations

### Integration Tests
- API endpoint responses
- Database transactions
- Scheduler execution

### End-to-End Tests
- Frontend article loading
- Navigation between sections
- Real-time updates

---

**Architecture Version:** 1.0  
**Last Updated:** 2026-05-24
