from datetime import datetime

from sqlalchemy import DateTime,ForeignKey,func
from sqlalchemy.orm import Mapped,mapped_column

class AuditMixin:
    created_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    created_by : Mapped[int | None]  = mapped_column(
        ForeignKey("users.id",ondelete="SET NULL"),
        nullable=True
    )

    updated_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_by : Mapped[int | None] = mapped_column(
        ForeignKey("users.id",ondelete="SET NULL"),
        nullable=True
    )