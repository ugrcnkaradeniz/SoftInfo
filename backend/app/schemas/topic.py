from pydantic import BaseModel, ConfigDict

from app.models.topic import TopicCategory


class TopicListItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: TopicCategory
    slug: str
    title_tr: str
    title_en: str
    summary_tr: str
    summary_en: str


class TopicDetail(TopicListItem):
    content_tr: str
    content_en: str
    real_world_example_tr: str | None = None
    real_world_example_en: str | None = None
