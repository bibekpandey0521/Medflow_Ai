from sqlalchemy import Boolean,String,true
from sqlalchemy.orm import Mapped,mapped_column,relationship
from typing import TYPE_CHECKING
from app.db.base import Base
from app.models.mixins import AuditMixin

if TYPE_CHECKING:
    from app.models.role_permissions import RolePermission
    from app.models.user_roles import UserRole

class Role(AuditMixin,Base):
    __tablename__ = "roles"
    id : Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )
    name : Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )
    description : Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
    is_active : Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=True
    )
    user_assignments: Mapped[list["UserRole"]] = relationship(
        "UserRole",
        back_populates="role",
        cascade = "all, delete-orphan"
    )
    permission_assignments: Mapped[list["RolePermission"]] = relationship(
        "RolePermission",
        back_populates="role",
        cascade="all, delete-orphan"
    )
