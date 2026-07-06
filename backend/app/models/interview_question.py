import enum

from sqlalchemy import Enum, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class QuestionDifficulty(str, enum.Enum):
    JUNIOR = "junior"
    MID = "mid"
    SENIOR = "senior"


class InterviewQuestion(Base):
    __tablename__ = "interview_questions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    difficulty: Mapped[QuestionDifficulty] = mapped_column(Enum(QuestionDifficulty), nullable=False, index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)
    tags: Mapped[str] = mapped_column(String(255), default="")

    question_tr: Mapped[str] = mapped_column(Text, nullable=False)
    question_en: Mapped[str] = mapped_column(Text, nullable=False)

    answer_tr: Mapped[str] = mapped_column(Text, nullable=False)
    answer_en: Mapped[str] = mapped_column(Text, nullable=False)

    real_world_example_tr: Mapped[str] = mapped_column(Text, nullable=True)
    real_world_example_en: Mapped[str] = mapped_column(Text, nullable=True)
