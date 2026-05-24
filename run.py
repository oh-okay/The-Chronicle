#!/usr/bin/env python3
"""
The Chronicle - Application Runner
Starts the FastAPI backend server.
"""
import os
import sys
import uvicorn
from pathlib import Path

# Add the project root to the path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from backend.config import API_HOST, API_PORT, DEBUG
from backend.database import init_db, seed_initial_data, get_session

if __name__ == "__main__":
    # Initialize database
    print("Initializing database...")
    engine = init_db()
    db = get_session(engine)
    seed_initial_data(db)
    db.close()
    print("Database initialized successfully!")
    
    # Start the server
    print(f"Starting The Chronicle API on {API_HOST}:{API_PORT}")
    print(f"Visit http://localhost:{API_PORT} to access the API")
    print(f"Frontend: Open frontend/index.html in your browser")
    
    uvicorn.run(
        "backend.main:app",
        host=API_HOST,
        port=API_PORT,
        reload=DEBUG,
        log_level="info",
    )
