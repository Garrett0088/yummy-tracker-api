from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import date


class ReviewBase(BaseModel):
    stars: int = 4
    status: str
    notes: Optional[str] = None
    date_tried: Optional[date] = None


class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(BaseModel):
    stars: Optional[int] = None
    status: Optional[str] = None
    notes: Optional[str] = None
    date_tried: Optional[date] = None


class ReviewOut(ReviewBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    item_id: int


class ItemBase(BaseModel):
    name: str
    restaurant: str
    category: str


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    restaurant: Optional[str] = None
    category: Optional[str] = None


class ItemOut(ItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    reviews: list[ReviewOut] = []
