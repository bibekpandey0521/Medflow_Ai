from sqlalchemy import Boolean,String,true
from sqlalchemy.orm import Mapped,mapped_column,relationship
from typing import TYPE_CHECKING
from app.db.base import Base
from app.models.mixins import AuditMixin

if TYPE_CHECKING:
    from app.models.role_permissions import RolePermission

class Permission(AuditMixin,Base):
    __tablename__ = "permissions"

    id : Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )
    name : Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )
    description : Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
    is_active : Mapped[bool] = mapped_column(
        Boolean,
        default = True,
        server_default=true(),
        nullable=False
    )
    role_assignments: Mapped[list["RolePermission"]] = relationship(
        "RolePermission",
        back_populates="permission",
        cascade="all, delete-orphan"
    )
