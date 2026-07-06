from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.topic import Topic
from app.schemas.topic import TopicDetail

router = APIRouter(prefix="/api/daily-tip", tags=["daily-tip"])


@router.get("", response_model=TopicDetail)
def get_daily_tip(db: Session = Depends(get_db)):
    topics = db.execute(select(Topic).order_by(Topic.id)).scalars().all()
    if not topics:
        raise HTTPException(status_code=404, detail="No topics available")
    index = date.today().toordinal() % len(topics)
    return topics[index]
