"""
table structure
CREATE TABLE IF NOT EXISTS session(
  session_id            UUID PRIMARY KEY DEFAULT uuidv7(),
  usr_id                UUID NOT NULL REFERENCES users(usr_id),
  token_hash            CHAR(64) NOT NULL UNIQUE,
  created_at            TIMESTAMPTZ NOT NULL DEFAULT now(),
  expires_at            TIMESTAMPTZ NOT NULL,
  last_used_at          TIMESTAMPTZ,
  revoked_at            TIMESTAMPTZ
);
"""

from models.db import Base
from sqlalchemy import func, ForeignKey, CHAR, DateTime
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from models.users import User


class Session(Base):
    __tablename__ = "session"
    session_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, server_default=func.uuidv7(monotonic=True)
    )
    usr_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.usr_id", ondelete="CASCADE"),
        nullable=False,
    )
    token_hash: Mapped[str] = mapped_column(CHAR(64), unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    last_used_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    revoked_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    user: Mapped["User"] = relationship("User", back_populates="session")
