# The Chronicle - Setup Guide

## Quick Start

### 1. Clone and Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd the-chronicle

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python run.py
```

This will:
- Initialize the SQLite database
- Seed initial world data (5 factions, rulers, cities)
- Start the FastAPI server on `http://localhost:8000`
- Begin world simulation ticks

### 3. Access the Application
- **API Documentation**: `http://localhost:8000/docs`
- **API Root**: `http://localhost:8000`
- **Frontend**: Open `frontend/index.html` in your browser

## Detailed Setup

### System Requirements
- Python 3.8 or higher
- pip (Python package manager)
- 100MB free disk space
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Step-by-Step Installation

#### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/the-chronicle.git
cd the-chronicle
```

#### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt.

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- FastAPI — Web framework
- Uvicorn — ASGI server
- SQLAlchemy — ORM
- APScheduler — Task scheduling
- Pydantic — Data validation
- Python-dotenv — Environment management

#### Step 4: Configure Environment (Optional)
```bash
cp .env.example .env
```

Edit `.env` to customize:
- `WORLD_TICK_INTERVAL` — How often world advances (seconds)
- `API_PORT` — Port for API server
- `WORLD_SEED` — Reproducible world generation

#### Step 5: Initialize Database
```bash
python run.py
```

On first run, this will:
1. Create `data/world.db` SQLite database
2. Create all tables
3. Seed initial data (5 factions, rulers, cities)
4. Start the server

You'll see:
```
Initializing database...
Database initialized successfully!
Starting The Chronicle API on 0.0.0.0:8000
Visit http://localhost:8000 to access the API
Frontend: Open frontend/index.html in your browser
```

#### Step 6: Access the Application

**Option A: API Documentation (Interactive)**
```
http://localhost:8000/docs
```
This opens Swagger UI where you can test all endpoints.

**Option B: Frontend (Newspaper UI)**
1. Open `frontend/index.html` in your browser
2. Or use a local server:
   ```bash
   # Python 3.7+
   python -m http.server 8080 --directory frontend
   ```
   Then visit `http://localhost:8080`

**Option C: API Directly**
```bash
# Get world state
curl http://localhost:8000/api/world/state

# Get factions
curl http://localhost:8000/api/factions

# Get articles
curl http://localhost:8000/api/articles
```

## Verification

### Check Database
```bash
# View database file
ls -lh data/world.db

# Query with sqlite3
sqlite3 data/world.db "SELECT COUNT(*) FROM factions;"
```

### Check API
```bash
# Should return world state
curl -s http://localhost:8000/api/world/state | python -m json.tool
```

### Check Frontend
1. Open `frontend/index.html` in browser
2. Should see "The Chronicle" newspaper layout
3. Should see faction cards with status bars
4. Should see article listings

## Troubleshooting

### "ModuleNotFoundError: No module named 'backend'"
**Solution**: Make sure you're running `python run.py` from the project root directory.

### "Address already in use"
**Solution**: Another process is using port 8000. Either:
- Kill the process: `lsof -ti:8000 | xargs kill -9`
- Change port in `.env`: `API_PORT=8001`

### "database is locked"
**Solution**: Close any other connections to the database and try again.

### Frontend shows "Loading..." forever
**Solution**: 
1. Check browser console (F12) for errors
2. Ensure API is running on `http://localhost:8000`
3. Check CORS settings in `backend/main.py`

### No articles appearing
**Solution**:
1. Wait for first world tick (default: 1 hour)
2. Or manually trigger: `curl -X POST http://localhost:8000/api/admin/tick`
3. Refresh the frontend page

## Development Workflow

### Making Changes

**Backend Changes**:
1. Edit files in `backend/`
2. Restart the server (Ctrl+C, then `python run.py`)
3. Test with `http://localhost:8000/docs`

**Frontend Changes**:
1. Edit files in `frontend/`
2. Refresh browser (Ctrl+R or Cmd+R)
3. Check browser console for errors (F12)

### Testing the Simulation

Manually trigger a world tick:
```bash
curl -X POST http://localhost:8000/api/admin/tick
```

Then check for new articles:
```bash
curl http://localhost:8000/api/articles | python -m json.tool
```

### Adding Test Data

Edit `backend/database.py` and modify `seed_initial_data()` to add more factions, rulers, or cities.

## Production Deployment

### Before Deploying

1. **Security**
   - Set `DEBUG=False` in `.env`
   - Change `WORLD_SEED` to something random
   - Use a strong secret key for JWT

2. **Database**
   - Migrate from SQLite to PostgreSQL
   - Set up regular backups
   - Update `DATABASE_URL` in `.env`

3. **Performance**
   - Use a production ASGI server (Gunicorn + Uvicorn)
   - Add caching (Redis)
   - Use a CDN for frontend assets

4. **Monitoring**
   - Set up logging
   - Monitor API response times
   - Track simulation performance

### Deployment Options

**Option 1: Heroku**
```bash
heroku create your-app-name
git push heroku main
```

**Option 2: Docker**
```dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run.py"]
```

**Option 3: Traditional VPS**
```bash
# Install on server
git clone <repo>
cd the-chronicle
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn -w 4 -k uvicorn.workers.UvicornWorker backend.main:app
```

## Next Steps

1. **Explore the API** — Visit `http://localhost:8000/docs`
2. **Read the README** — Understand the architecture
3. **Trigger Events** — Use `curl -X POST http://localhost:8000/api/admin/tick`
4. **Customize** — Add new event types, journalists, or factions
5. **Deploy** — Follow production deployment guide

## Support

For issues:
1. Check browser console (F12)
2. Check terminal output
3. Review error messages
4. Check `data/world.db` exists
5. Verify Python version: `python --version`

## Useful Commands

```bash
# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Run application
python run.py

# Trigger world tick
curl -X POST http://localhost:8000/api/admin/tick

# Get all factions
curl http://localhost:8000/api/factions

# Get recent articles
curl http://localhost:8000/api/articles

# View API docs
http://localhost:8000/docs

# View database
sqlite3 data/world.db ".tables"
```

---

**You're all set!** The Chronicle is ready to run. Start the server and watch a fantasy civilization unfold through journalism.
