from fastapi import APIRouter,HTTPException,Path,Form
from app.models.event import Event,EventCreate,EventPublic
from typing import Annotated
from app.data.db import SessionDep
from sqlmodel import select,delete

router = APIRouter(prefix="/events")

@router.get("/")
def get_all_events(
        session:SessionDep
)->list[EventPublic]:
    """Returns the list of events"""
    statement=select(Event)
    events=session.execute(statement).all()
    return events





