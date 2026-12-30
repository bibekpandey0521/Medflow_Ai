from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column,relationship
from sqlalchemy import Boolean, String, true
from typing import TYPE_CHECKING
from app.db.base import Base
from app.models.mixins import AuditMixin

if TYPE_CHECKING:
    from app.models.user_roles import UserRole

class User(AuditMixin, Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )
    role_assignments : Mapped[list["UserRole"]] = relationship(
        "UserRole",
        back_populates="user",
        foreign_keys="UserRole.user_id",
        cascade="all, delete-orphan"
    )
