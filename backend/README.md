# AI Interview Coach

## Features

- JWT Authentication
- AI Interview Simulation
- Follow-up Questions
- Interview History
- Feedback & Scoring
- Analytics Dashboard

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Groq

## Setup

pip install -r requirements.txt

cp .env.example .env

alembic upgrade head

uvicorn app.main:app --reload