from datetime import datetime
from sqlalchemy import Text, Enum, TIMESTAMP, func
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base
from .mixin.int_id_pk import IdIntPkMix
from core.types.incident import IncidentStatus, IncidentSource


class Incident(Base, IdIntPkMix):
    description: Mapped[str] = mapped_column(Text(), nullable=False)
    status: Mapped[IncidentStatus] = mapped_column(
        Enum(IncidentStatus, name="incident_status"),
        nullable=False,
        index=True,
    )
    source: Mapped[IncidentSource] = mapped_column(
        Enum(IncidentSource, name="incident_source"),
        nullable=False,
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True),
        server_default=func.now(),
        nullable=False,
        index=True,
    )
