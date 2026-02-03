"""Note model for DobryDo."""

from datetime import datetime

from sqlalchemy import JSON, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from dobrydo.db import Base


class Note(Base):
    """Note model representing a note."""

    __tablename__: str = "Note"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    content: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(), nullable=False
    )
    tags: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
