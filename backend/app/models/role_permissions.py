from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING
from app.db.base import Base
from app.models.mixins import AuditMixin

if TYPE_CHECKING:
    from app.models.permission import Permission
    from app.models.roles import Role
class RolePermission(AuditMixin, Base):

    __tablename__ = "role_permissions"

    role_id: Mapped[int] = mapped_column(
        ForeignKey("roles.id", ondelete="CASCADE"),
        primary_key=True
    )

    permission_id: Mapped[int] = mapped_column(
        ForeignKey("permissions.id", ondelete="CASCADE"),
        primary_key=True
    )

    role: Mapped["Role"] = relationship(
        "Role",
        back_populates="permission_assignments"
    )

    permission: Mapped["Permission"] = relationship(
        "Permission",
        back_populates="role_assignments"
    )
