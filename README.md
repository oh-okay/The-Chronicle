# The Chronicle

**An AI-powered fantasy newspaper covering events from a living simulated world.**

The Chronicle is a full-stack web application that simulates a persistent fantasy civilization and automatically generates believable newspaper articles from world events. Every article is procedurally generated from a complex world simulation featuring kingdoms, factions, rulers, economies, and cascading consequences.

## Overview

The Chronicle combines three core systems:

1. **World Simulation Engine** — A persistent simulation of a fantasy world with autonomous entities making decisions
2. **Procedural News Generator** — AI-powered article generation from world events with faction bias
3. **Immersive Newspaper UI** — An old-world newspaper aesthetic with modern journalism

The world advances on scheduled "ticks" (hourly or daily). During each tick, simulated entities make decisions that cascade into events, which are then converted into newspaper articles and published on the site.

## Features

### World Simulation
- **Factions** — Kingdoms, empires, and organizations with unique traits
- **Rulers** — Leaders with personalities, health, popularity, and reign histories
- **Cities** — Settlements with populations, wealth, and trade networks
- **Armies** — Military forces with strength, morale, and strategic positioning
- **Trade Routes** — Economic connections between factions
- **Events** — Probabilistic world events including:
  - Ruler deaths and assassinations
  - War declarations and battles
  - Plagues and disasters
  - Economic booms and crashes
  - Elections and political upheaval
  - Religious schisms and rebellions
  - Discoveries and technological breakthroughs
  - Trade route collapses and alliances

### News Generation
- **Procedural Articles** — Events are converted into believable newspaper articles
- **Journalist Personalities** — A roster of journalists with specialties and biases
- **Faction Bias** — Articles reflect the perspective of different factions
- **Varied Styles** — Analytical, optimistic, cynical, and investigative reporting
- **Reliability Ratings** — Some journalists are more trustworthy than others
- **Dynamic Headlines** — Context-aware headlines for each event

### Frontend
- **Old-World Aesthetic** — Medieval parchment meets modern Bloomberg terminal
- **Newspaper Layout** — Traditional three-column layout with featured stories
- **Faction Dashboard** — Real-time faction status with stability, military, and economic metrics
- **Event Timeline** — Chronological view of world events
- **Article Categories** — Politics, War, Economy, Disasters, Science, Religion
- **Responsive Design** — Works on desktop, tablet, and mobile
- **Dark Theme** — Immersive dark fantasy aesthetic

## Architecture

### Backend Stack
- **Framework** — FastAPI (Python)
- **Database** — SQLite with SQLAlchemy ORM
- **Scheduler** — APScheduler for world ticks
- **API** — RESTful endpoints for all data

### Frontend Stack
- **HTML/CSS/JavaScript** — Vanilla frontend (no frameworks)
- **Styling** — Custom CSS with dark fantasy theme
- **API Communication** — Fetch API for real-time updates

### Project Structure
```
the-chronicle/
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration and settings
│   ├── models.py            # SQLAlchemy models
│   ├── database.py          # Database initialization
│   ├── simulation.py        # World simulation engine
│   └── news_generator.py    # Procedural news generation
├── frontend/
│   ├── index.html           # Main HTML page
│   ├── styles.css           # Styling
│   └── app.js               # Frontend application
├── data/                    # Database storage
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip or conda
- Modern web browser

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd the-chronicle
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings if needed
   ```

5. **Run the application**
   ```bash
   python run.py
   ```

6. **Access the application**
   - API: `http://localhost:8000`
   - Frontend: Open `frontend/index.html` in your browser
   - API Documentation: `http://localhost:8000/docs`

## Usage

### Starting the World Simulation

The world simulation automatically starts when the application runs. World ticks occur at intervals defined by `WORLD_TICK_INTERVAL` (default: 3600 seconds = 1 hour).

### Manual World Tick

To manually trigger a world tick (useful for testing):

```bash
curl -X POST http://localhost:8000/api/admin/tick
```

### API Endpoints

#### World State
- `GET /api/world/state` — Get current world state (tick, year, season)

#### Factions
- `GET /api/factions` — List all factions
- `GET /api/factions/{faction_id}` — Get faction details

#### Articles
- `GET /api/articles` — Get recent articles
- `GET /api/articles/{article_id}` — Get specific article
- `GET /api/articles/category/{category}` — Get articles by category

#### Events
- `GET /api/events` — Get world events

### Frontend Navigation

- **Home** — Featured articles and breaking news
- **Politics** — Political intrigue and leadership changes
- **War** — Military conflicts and declarations
- **Economy** — Trade, markets, and economic reports
- **Disasters** — Plagues, famines, and catastrophes
- **Factions** — Detailed faction information and status
- **Archive** — Historical article search

## Configuration

Edit `.env` to customize:

```env
# Database
DATABASE_URL=sqlite:///./data/world.db

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=False

# World Simulation
WORLD_TICK_INTERVAL=3600
WORLD_SEED=42
INITIAL_YEAR=1000

# Frontend
FRONTEND_URL=http://localhost:3000
```

### World Simulation Parameters

- **WORLD_TICK_INTERVAL** — Seconds between world ticks (default: 3600)
- **WORLD_SEED** — Random seed for reproducible worlds (default: 42)
- **INITIAL_YEAR** — Starting year of the simulation (default: 1000)

## Database Schema

### Core Tables

**Factions** — Kingdoms, empires, and organizations
- name, government_type, color, religion, stability, military_strength, economic_power, population, treasury

**Rulers** — Leaders of factions
- name, faction_id, title, age, personality, health, popularity, reign_start, is_alive

**Cities** — Settlements and capitals
- name, faction_id, population, wealth, stability, trade_value, is_capital

**Armies** — Military forces
- name, faction_id, size, strength, morale, location, is_active

**TradeRoutes** — Economic connections
- faction_a_id, faction_b_id, value, is_active

**WorldEvents** — Simulated events
- event_type, faction_id, ruler_id, city_id, army_id, description, impact, severity, tick

**Articles** — Published news articles
- title, headline, content, category, faction_bias, author, world_event_id, tick, is_featured, views

**WorldState** — Current simulation state
- current_tick, current_year, current_season, last_tick_at

## Simulation Events

The world simulation generates the following event types:

| Event | Probability | Impact |
|-------|-------------|--------|
| Ruler Death | 5% | Stability ↓, Military ↓ |
| War Declaration | 8% | Stability ↓, Military ↑, Economy ↓ |
| Plague | 3% | Population ↓, Stability ↓ |
| Trade Collapse | 6% | Economy ↓ |
| Election | 4% | Stability ↑ |
| Assassination | 4% | Stability ↓, Military ↓ |
| Alliance Formed | 7% | Stability ↑, Military ↑ |
| Economic Boom | 5% | Economy ↑, Population ↑ |
| Crop Failure | 4% | Economy ↓, Population ↓, Stability ↓ |
| Discovery | 3% | Economy ↑ |
| Rebellion | 4% | Stability ↓, Military ↓ |
| Religious Schism | 2% | Stability ↓ |

## Extending the System

### Adding New Event Types

1. Add event generator in `backend/simulation.py`:
   ```python
   def _generate_custom_event(self, context: SimulationContext) -> Dict[str, Any]:
       return {
           "type": "custom_event",
           "severity": 0.5,
           "description": "Something happened",
           "impact": {"stability": -0.1},
       }
   ```

2. Add article template in `backend/news_generator.py`:
   ```python
   "custom_event": [
       "A custom event has occurred.",
       "Something remarkable happened.",
   ]
   ```

3. Add probability in `_generate_events()`:
   ```python
   event_chances = {
       "custom_event": 0.05,
       # ... other events
   }
   ```

### Adding New Journalists

Edit `backend/news_generator.py` and add to `_initialize_journalists()`:

```python
{
    "name": "Your Journalist Name",
    "specialty": "topic",
    "bias": "perspective",
    "style": "writing_style",
    "reliability": 0.8,
}
```

### Adding New Factions

Edit `backend/database.py` and add to `seed_initial_data()`:

```python
factions_data.append({
    "name": "New Faction",
    "government_type": "monarchy",
    "color": "#HEXCOLOR",
    "religion": "Religion Name",
    "description": "Description",
    # ... other attributes
})
```

## Performance Considerations

- **Database** — SQLite is suitable for development; upgrade to PostgreSQL for production
- **Scheduler** — APScheduler runs in-process; use Celery for distributed scheduling
- **API** — FastAPI is fast; consider caching for high-traffic scenarios
- **Frontend** — Vanilla JavaScript is lightweight; consider a framework for complex UIs

## Future Enhancements

### Planned Features
- Multiple competing newspapers with different biases
- Interactive faction map with real-time conflicts
- AI-generated political cartoons and propaganda
- Multiplayer influence system
- NPC interviews and quotes
- Live ticker for breaking news
- Exportable world history timeline
- Advanced faction diplomacy system
- Economic simulation with supply/demand
- Plague spread mechanics
- Religious conversion systems

### Stretch Goals
- Machine learning for event prediction
- Natural language processing for article generation
- Voice-generated news broadcasts
- Real-time multiplayer world interaction
- Persistent world across server restarts
- Web3 integration for decentralized journalism

## Development

### Running Tests

```bash
pytest tests/
```

### Code Style

```bash
black backend/
flake8 backend/
```

### Database Migrations

```bash
alembic init migrations
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

## Troubleshooting

### Database Issues
- **"database is locked"** — Close other connections to the database
- **"no such table"** — Run `python run.py` to initialize the database

### API Issues
- **CORS errors** — Ensure frontend URL matches `FRONTEND_URL` in `.env`
- **Connection refused** — Check that API is running on correct host/port

### Frontend Issues
- **Articles not loading** — Check browser console for API errors
- **Styling issues** — Clear browser cache and refresh

## License

MIT License - Feel free to use, modify, and distribute this project.

---

**The Chronicle** — *A living fantasy civilization observed through journalism.*
