"""Strict Pydantic v2 request/response models & validators."""

from pydantic import BaseModel, ConfigDict


class StrictModel(BaseModel):
    """Base schema forbidding unexpected fields."""

    model_config = ConfigDict(extra="forbid")
