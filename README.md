# Vesti

> "You don't always need more clothes. Sometimes you just need to see what you already have differently."

Vesti is an AI-powered digital wardrobe and personal stylist. It helps you rediscover the clothing you already own by generating creative outfit combinations from your own wardrobe. It is **not** a shopping app.

## Status

Early MVP, built as a Python learning project.

- [x] Project setup (FastAPI, SQLite, SQLAlchemy)
- [x] Wardrobe CRUD (add, view, edit, delete clothing items)
- [ ] Outfit generation engine
- [ ] Filters: occasion, weather, mood
- [ ] "Not worn lately" suggestions
- [ ] Interactive web interface
- [ ] AI-written outfit descriptions

## Tech stack

- Python 3.14
- FastAPI and Uvicorn
- SQLAlchemy and SQLite
- Pydantic

## Getting started

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/Scripts/activate      # Git Bash on Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python -m uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs to try the API.

## Project structure

```
app/
├── main.py        # starts the app
├── database.py    # database connection
├── models/        # database tables
├── schemas/       # data validation
└── routes/        # API endpoints
```