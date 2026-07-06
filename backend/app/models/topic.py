import enum

from sqlalchemy import Enum, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class TopicCategory(str, enum.Enum):
    ISTQB = "istqb"
    SOFT_SKILLS = "soft_skills"


class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category: Mapped[TopicCategory] = mapped_column(Enum(TopicCategory), nullable=False, index=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, nullable=False, index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)

    title_tr: Mapped[str] = mapped_column(String(255), nullable=False)
    title_en: Mapped[str] = mapped_column(String(255), nullable=False)

    summary_tr: Mapped[str] = mapped_column(Text, nullable=False)
    summary_en: Mapped[str] = mapped_column(Text, nullable=False)

    content_tr: Mapped[str] = mapped_column(Text, nullable=False)
    content_en: Mapped[str] = mapped_column(Text, nullable=False)

    real_world_example_tr: Mapped[str] = mapped_column(Text, nullable=True)
    real_world_example_en: Mapped[str] = mapped_column(Text, nullable=True)
