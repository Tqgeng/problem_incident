from typing import Optional

from fastapi import APIRouter, status, HTTPException
from fastapi.params import Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from api.api_v1 import fastapi_users_router
from core.config import settings
from core.models import db_helper, User
from core.shemas.incident import (
    IncidentCreate,
    IncidentUpdate,
    IncidentRead,
)
from core.types.incident import IncidentStatus
from crud import incidents as incidents_crud

router = APIRouter(
    prefix=settings.api.v1.incidents,
    tags=["Incidents"],
)


@router.post("", response_model=IncidentRead)
async def create_incident(
    incident_create: IncidentCreate,
    session: AsyncSession = Depends(db_helper.session_getter),
    user: User = Depends(fastapi_users_router.current_active_user),
):
    incident = await incidents_crud.create_incident(
        session=session,
        incident_create=incident_create,
    )
    return incident


@router.get("", response_model=list[IncidentRead])
async def get_incidents(
    status: Optional[IncidentStatus] = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    session: AsyncSession = Depends(db_helper.session_getter),
    user: User = Depends(fastapi_users_router.current_active_user),
):
    incident = await incidents_crud.get_all_incidents(
        session=session,
        status=status,
        limit=limit,
        offset=offset,
    )
    return incident


@router.patch("/{incident_id}", response_model=IncidentRead)
async def update_incident(
    incident_id: int,
    incident_update: IncidentUpdate,
    session: AsyncSession = Depends(db_helper.session_getter),
    user: User = Depends(fastapi_users_router.current_active_user),
):
    incident = await incidents_crud.update_incident(
        session=session,
        incident_update=incident_update,
        incident_id=incident_id,
    )
    if not incident:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Incident not found",
        )
    return incident
