from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import daily_tip, interview_questions, search, topics

app = FastAPI(title="SoftInfo API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(topics.router)
app.include_router(interview_questions.router)
app.include_router(daily_tip.router)
app.include_router(search.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok"}
