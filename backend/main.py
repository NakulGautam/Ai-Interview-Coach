from fastapi import FastAPI
from app.core.config import settings
from app.api.auth.routes import router as auth_router
from app.api.interviews.routes import router as interview_router

from app.api.chat.routes import (
router as chat_router
)
from app.api.health.routes import (
    router as health_router
)
from app.api.analytics.routes import (
    router as analytics_router
)
from app.core.exceptions import (
    global_exception_handler
)

from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="AI Interview Coach",
    description="Production-ready AI Interview Simulator",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://ai-interview-coach-pearl-psi.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)

app.include_router(
    health_router
)
app.include_router(auth_router)
app.include_router(interview_router)
app.include_router(chat_router)
app.include_router(
    analytics_router
)

@app.get("/")
def root():
    return {
        "message": "AI Interview Coach API"
    }

@app.on_event("startup")
def startup():
    if not settings.GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY missing"
        )


