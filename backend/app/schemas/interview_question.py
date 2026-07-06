from pydantic import BaseModel, ConfigDict

from app.models.interview_question import QuestionDifficulty


class InterviewQuestionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    difficulty: QuestionDifficulty
    tags: str
    question_tr: str
    question_en: str
    answer_tr: str
    answer_en: str
    real_world_example_tr: str | None = None
    real_world_example_en: str | None = None
