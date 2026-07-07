from fastapi import APIRouter, Depends, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.interview_question import InterviewQuestion
from app.models.topic import Topic
from app.schemas.search import SearchResponse

router = APIRouter(prefix="/api/search", tags=["search"])

RESULT_LIMIT = 5


@router.get("", response_model=SearchResponse)
def search(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    pattern = f"%{q.strip()}%"

    topics = (
        db.execute(
            select(Topic)
            .where(
                or_(
                    Topic.title_tr.ilike(pattern),
                    Topic.title_en.ilike(pattern),
                    Topic.summary_tr.ilike(pattern),
                    Topic.summary_en.ilike(pattern),
                )
            )
            .order_by(Topic.order_index)
            .limit(RESULT_LIMIT)
        )
        .scalars()
        .all()
    )

    questions = (
        db.execute(
            select(InterviewQuestion)
            .where(
                or_(
                    InterviewQuestion.question_tr.ilike(pattern),
                    InterviewQuestion.question_en.ilike(pattern),
                )
            )
            .order_by(InterviewQuestion.order_index)
            .limit(RESULT_LIMIT)
        )
        .scalars()
        .all()
    )

    return SearchResponse(topics=topics, questions=questions)
