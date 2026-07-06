from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.topic import Topic, TopicCategory
from app.schemas.topic import TopicDetail, TopicListItem

router = APIRouter(prefix="/api/topics", tags=["topics"])


@router.get("", response_model=list[TopicListItem])
def list_topics(
    category: TopicCategory = Query(...),
    db: Session = Depends(get_db),
):
    stmt = (
        select(Topic)
        .where(Topic.category == category)
        .order_by(Topic.order_index, Topic.id)
    )
    return db.execute(stmt).scalars().all()


@router.get("/{slug}", response_model=TopicDetail)
def get_topic(slug: str, db: Session = Depends(get_db)):
    topic = db.execute(select(Topic).where(Topic.slug == slug)).scalar_one_or_none()
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return topic
