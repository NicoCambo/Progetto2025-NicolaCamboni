from fastapi import APIRouter,HTTPException,Path
from app.models.user import User,UserPublic
from app.data.db import SessionDep
from sqlmodel import select,delete

router = APIRouter(prefix="/users")

@router.get("/")
def get_all_users(
        session: SessionDep
) -> list[UserPublic]:
    """Returns the list of users"""
    statement = select(User)
    events = session.exec(statement).all()
    return events


