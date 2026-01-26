from fastapi import APIRouter,HTTPException,Path
from app.models.event import Event,EventCreate,EventPublic
from app.models.user import User,UserCreate
from app.models.registration import Registration
from typing import Annotated
from app.data.db import SessionDep
from sqlmodel import select,delete

router = APIRouter(prefix="/events")

@router.get("/")
def get_all_events(
        session: SessionDep
) -> list[EventPublic]:
    """Returns the list of events"""
    statement = select(Event)
    events = session.exec(statement).all()
    return events

@router.post("/")
def add_event(event: EventCreate, session:SessionDep):
    """Adds a new event"""
    validate_event = Event.model_validate(event)
    session.add(validate_event)
    session.commit()
    return "Event successfully added"

@router.delete("/")
def delete_all_events(session: SessionDep):
    """Deletes all events"""
    statement1 = delete(Registration)
    statement2 = delete(Event)
    session.exec(statement1)
    session.exec(statement2)
    session.commit()
    return "All events successfully deleted"

@router.get("/{id}")
def get_event_by_id(
        session: SessionDep,
        id: Annotated[int, Path(description = "The ID of the event to get")]
) -> EventPublic:
    """Returns the event by id"""
    event = session.get(Event, id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    return event

@router.put("/{id}")
def update_event(
        session: SessionDep,
        id: Annotated[int, Path(description = "The ID of the event to update")],
        new_event: EventCreate):
    """Updates a new event"""
    event = session.get(Event, id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    event.title = new_event.title
    event.description = new_event.description
    event.date = new_event.date
    event.location = new_event.location
    session.add(event)
    session.commit()
    return "Event successfully updated"

@router.delete("/{id}")
def delete_event(
        session: SessionDep,
        id: Annotated[int, Path(description = "The ID of the event to delete")]):
    """Deletes an event"""
    event = session.get(Event, id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    statement = delete(Registration).where(Registration.event_id == id)
    session.exec(statement)
    session.delete(event)
    session.commit()
    return "Event successfully deleted"

@router.post("/{id}/register")
def register_event(
        user: UserCreate,
        session: SessionDep,
        id: Annotated[int, Path(description = "The ID of the event to register")],
):
    """Registers an event"""
    event = session.get(Event, id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found")
    existing_user = session.get(User, user.username)
    if existing_user is None:
        session.add(User.model_validate(user))
    else:
        if existing_user.name != user.name or existing_user.email != user.email:
            raise HTTPException(status_code=400, detail="Username already exists but with different details")
    registration = Registration(username=user.username, event_id=id)
    session.add(registration)
    session.commit()
    return "Registration successful"




