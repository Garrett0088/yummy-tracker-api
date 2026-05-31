from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    restaurant = Column(String, nullable=False)
    category = Column(String, nullable=False)

    reviews = relationship("Review", back_populates="item", cascade="all, delete-orphan")


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("items.id"), nullable=False)
    stars = Column(Integer, nullable=False, default=4)
    status = Column(String, nullable=False)
    notes = Column(String, nullable=True)
    date_tried = Column(Date, nullable=True)

    item = relationship("Item", back_populates="reviews")
