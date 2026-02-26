from sqlalchemy import Column, Integer, String, Text, DateTime
from .database import Base
from datetime import datetime


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    file_path = Column(String(300), nullable=True)

    # Timestamps
    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )