from pydantic import BaseModel

from app.schemas.interview_question import InterviewQuestionOut
from app.schemas.topic import TopicListItem


class SearchResponse(BaseModel):
    topics: list[TopicListItem]
    questions: list[InterviewQuestionOut]
