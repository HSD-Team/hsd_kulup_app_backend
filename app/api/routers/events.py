"""Etkinlik, kayıt ve QR yoklama uç noktaları."""

from typing import Annotated

from fastapi import APIRouter, Query, Response

from app.api.deps import (
    AdminDep,
    AttendanceServiceDep,
    CurrentUserDep,
    EventServiceDep,
    RegistrationServiceDep,
)
from app.schemas.event import (
    AttendanceCodeRead,
    AttendanceCreate,
    AttendanceRead,
    EventCreate,
    EventRead,
    EventUpdate,
    RegistrationRead,
)

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[EventRead])
def list_events(
    user: CurrentUserDep,
    service: EventServiceDep,
    limit: Annotated[int, Query(ge=1, le=50)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[EventRead]:
    """Yaklaşan etkinlikler, en yakını önce. KB5'e kadar sahte veri."""
    return service.list_upcoming(user, limit, offset)


@router.get("/{event_id}", response_model=EventRead)
def get_event(event_id: int, user: CurrentUserDep, service: EventServiceDep) -> EventRead:
    """Etkinlik detayı. KB6'ya kadar sahte veri."""
    return service.get(event_id, user)


@router.post("", response_model=EventRead, status_code=201)
def create_event(data: EventCreate, admin: AdminDep, service: EventServiceDep) -> EventRead:
    """Yönetici etkinlik ekler. KB7'ye kadar sahte veri (kaydedilmez)."""
    return service.create(data, admin)


@router.patch("/{event_id}", response_model=EventRead)
def update_event(
    event_id: int, data: EventUpdate, admin: AdminDep, service: EventServiceDep
) -> EventRead:
    """Yönetici etkinliği değiştirir. KB15'e kadar sahte veri."""
    return service.update(event_id, data)


@router.delete("/{event_id}", status_code=204)
def delete_event(event_id: int, admin: AdminDep, service: EventServiceDep) -> Response:
    """Yönetici etkinliği siler. KB15'e kadar hiçbir şey silinmez."""
    service.delete(event_id)
    return Response(status_code=204)


@router.post("/{event_id}/registrations", response_model=RegistrationRead, status_code=201)
def register(
    event_id: int, user: CurrentUserDep, service: RegistrationServiceDep
) -> RegistrationRead:
    """Üye etkinliğe kayıt olur. KB8'e kadar sahte veri (kaydedilmez)."""
    return service.register(event_id, user)


@router.delete("/{event_id}/registrations/me", status_code=204)
def cancel_registration(
    event_id: int, user: CurrentUserDep, service: RegistrationServiceDep
) -> Response:
    """Üye kaydını iptal eder. KB9'a kadar hiçbir şey silinmez."""
    service.cancel(event_id, user)
    return Response(status_code=204)


@router.post("/{event_id}/attendance-code", response_model=AttendanceCodeRead)
def create_attendance_code(
    event_id: int, admin: AdminDep, service: AttendanceServiceDep
) -> AttendanceCodeRead:
    """Yönetici QR yoklama kodu üretir (5 dakika geçerli). KB10'a kadar sahte kod."""
    return service.create_code(event_id)


@router.post("/{event_id}/attendance", response_model=AttendanceRead, status_code=201)
def check_in(
    event_id: int, data: AttendanceCreate, user: CurrentUserDep, service: AttendanceServiceDep
) -> AttendanceRead:
    """Üye QR kodunu okutur, yoklaması alınır. KB11'e kadar sahte veri."""
    return service.check_in(event_id, user, data.code)
