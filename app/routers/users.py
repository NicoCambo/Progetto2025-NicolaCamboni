from fastapi import APIRouter,HTTPException,Path
from app.models.user import User,UserPublic,UserCreate
from app.data.db import SessionDep
from sqlmodel import select,delete
from typing import Annotated

router = APIRouter(prefix="/users")

@router.get("/")
def get_all_users(
        session: SessionDep
) -> list[UserPublic]:
    """Returns the list of users"""
    statement = select(User)
    events = session.exec(statement).all()
    return events

@router.post("/")
def add_user(user: UserCreate, session:SessionDep):
    """Adds a new user"""
    validate_event = User.model_validate(user)
    session.add(validate_event)
    session.commit()
    return "Event successfully added"

@router.delete("/")
def delete_all_users(session: SessionDep):
    """Deletes all users"""
    statement = delete(User)
    session.exec(statement)
    session.commit()
    return "All events successfully deleted"

@router.get("/{username}")
def get_user_by_username(
        session: SessionDep,
        username: Annotated[str, Path(description = "The username of the user to get")]
) -> UserPublic:
    """Returns the user by username"""
    user = session.get(User, username)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{username}")
def delete_user(
        session: SessionDep,
        username: Annotated[str, Path(description = "The username of the user to delete")]):
    """Deletes an user"""
    user = session.get(User, username)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    session.delete(user)
    session.commit()
    return "User successfully deleted"

