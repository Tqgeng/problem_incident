from typing import Sequence, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import Incident
from core.shemas.incident import IncidentCreate, IncidentUpdate
from core.types.incident import IncidentStatus


async def create_incident(
    session: AsyncSession,
    incident_create: IncidentCreate,
) -> Incident:
    incident = Incident(**incident_create.model_dump())
    session.add(incident)
    await session.commit()
    await session.refresh(incident)
    return incident


async def get_incident_by_id(
    session: AsyncSession,
    incident_id: int,
) -> Incident | None:
    return await session.get(Incident, incident_id)


async def get_all_incidents(
    session: AsyncSession,
    status: Optional[IncidentStatus] = None,
    limit: int = 50,
    offset: int = 0,
) -> Sequence[Incident]:
    stmt = select(Incident)
    if status is not None:
        stmt = (
            stmt.where(Incident.status == status)
            .order_by(Incident.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
    result = await session.scalars(stmt)
    return result.all()


async def update_incident(
    session: AsyncSession,
    incident_update: IncidentUpdate,
    incident_id: int,
) -> Incident | None:
    incident = await session.get(Incident, incident_id)
    if not incident:
        return None
    for key, value in incident_update.model_dump(exclude_unset=True).items():
        setattr(incident, key, value)
    await session.commit()
    await session.refresh(incident)
    return incident
