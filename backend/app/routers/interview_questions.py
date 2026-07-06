from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.interview_question import InterviewQuestion, QuestionDifficulty
from app.schemas.interview_question import InterviewQuestionOut

router = APIRouter(prefix="/api/interview-questions", tags=["interview-questions"])


@router.get("", response_model=list[InterviewQuestionOut])
def list_interview_questions(
    difficulty: QuestionDifficulty | None = Query(None),
    db: Session = Depends(get_db),
):
    stmt = select(InterviewQuestion).order_by(InterviewQuestion.order_index, InterviewQuestion.id)
    if difficulty is not None:
        stmt = stmt.where(InterviewQuestion.difficulty == difficulty)
    return db.execute(stmt).scalars().all()
