from fastapi import APIRouter,HTTPException,Query
from app.models.registration import Registration
from app.data.db import SessionDep
from typing import Annotated
from sqlmodel import select,delete

router = APIRouter(prefix="/registrations")

@router.get("/")
def get_all_registrations(
        session: SessionDep
) -> list[Registration]:
    """Returns the list of registrations"""
    statement = select(Registration)
    registrations = session.exec(statement).all()
    return registrations

@router.delete("/")
def delete_registration(
        session: SessionDep,
        username: Annotated[str, Query(description = "The username of the registration to delete")],
        event_id: Annotated[int, Query(description = "The event_id of the registration to delete")]
):
    """Deletes a registration"""
    registration = session.get(Registration, (username, event_id))
    if registration is None:
        raise HTTPException(status_code=404, detail="Registration not found")
    session.delete(registration)
    session.commit()
    return "Registration successfully deleted"

