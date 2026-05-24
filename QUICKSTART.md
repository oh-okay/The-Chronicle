# The Chronicle - Quick Start Guide

## 🚀 Get Running in 5 Minutes

### 1. Extract the Archive
```bash
unzip the-chronicle-standalone.zip
cd the-chronicle-standalone
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python run.py
```

You should see:
```
Initializing database...
Database initialized successfully!
Starting The Chronicle API on 0.0.0.0:8000
Visit http://localhost:8000 to access the API
Frontend: Open frontend/index.html in your browser
```

### 5. Access the Application

**Option A: API Documentation (Recommended)**
- Visit: `http://localhost:8000/docs`
- Try the endpoints interactively

**Option B: Frontend Newspaper**
- Open `frontend/index.html` in your browser
- Or use Python's built-in server:
  ```bash
  python -m http.server 8080 --directory frontend
  ```
  Then visit: `http://localhost:8080`

## 📰 What You'll See

1. **Masthead** — "THE CHRONICLE" with world date and tick counter
2. **Navigation** — Sections for Politics, War, Economy, Disasters, Factions, Archive
3. **Featured Article** — Latest breaking news
4. **Three-Column Layout** — Breaking News, Politics, Markets
5. **Faction Status** — Real-time faction metrics with status bars
6. **Event Timeline** — World events as they happen

## 🎮 Testing the Simulation

### Trigger a Manual World Tick
```bash
curl -X POST http://localhost:8000/api/admin/tick
```

Then refresh the frontend to see new articles!

### Check API Endpoints
```bash
# Get world state
curl http://localhost:8000/api/world/state

# Get all factions
curl http://localhost:8000/api/factions

# Get recent articles
curl http://localhost:8000/api/articles

# Get events
curl http://localhost:8000/api/events
```

## 📚 Documentation

- **README.md** — Full project overview and features
- **SETUP.md** — Detailed installation and troubleshooting
- **ARCHITECTURE.md** — Technical architecture and design
- **QUICKSTART.md** — This file

## ⚙️ Configuration (Optional)

Edit `.env` to customize:
```env
WORLD_TICK_INTERVAL=3600    # Seconds between ticks (1 hour default)
API_PORT=8000               # API server port
WORLD_SEED=42               # Random seed for reproducible worlds
```

## 🐛 Troubleshooting

**"ModuleNotFoundError: No module named 'backend'"**
- Make sure you're in the project root directory

**"Address already in use"**
- Port 8000 is in use. Change it in `.env`: `API_PORT=8001`

**Frontend shows "Loading..." forever**
- Check browser console (F12) for errors
- Ensure API is running on `http://localhost:8000`

**No articles appearing**
- Wait for the first world tick (1 hour by default)
- Or manually trigger: `curl -X POST http://localhost:8000/api/admin/tick`

## 🚀 Next Steps

1. **Explore the API** — Visit `http://localhost:8000/docs`
2. **Read the README** — Learn about features and architecture
3. **Customize** — Add new event types, journalists, or factions
4. **Deploy** — Follow the production guide in SETUP.md
5. **Extend** — Build on top of the simulation

## 📝 Project Structure

```
the-chronicle-standalone/
├── backend/              # Python FastAPI backend
│   ├── main.py          # API server
│   ├── simulation.py     # World simulation engine
│   ├── news_generator.py # Article generation
│   ├── models.py        # Database models
│   ├── database.py      # Database initialization
│   └── config.py        # Configuration
├── frontend/            # HTML/CSS/JavaScript
│   ├── index.html       # Main page
│   ├── styles.css       # Styling
│   └── app.js           # Application logic
├── data/                # SQLite database (auto-created)
├── run.py               # Entry point
├── requirements.txt     # Python dependencies
└── README.md            # Full documentation
```

## 💡 Key Concepts

**World Ticks** — The simulation advances at regular intervals (default: 1 hour). Each tick:
- Generates random events (wars, deaths, plagues, etc.)
- Creates news articles about those events
- Updates faction statistics

**Faction Bias** — Each faction gets its own version of events, reflecting their perspective

**Procedural Generation** — Articles are generated from templates with dynamic content

**Persistent World** — The database stores all history; you can query past events

---

**Ready to explore a living fantasy world?** Start the server and dive in! 🏰
