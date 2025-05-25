from sqlmodel import create_engine, SQLModel, Session
from typing import Annotated
from fastapi import Depends
import os
from faker import Faker
from app.config import config
from app.models.event import Event #NOQA
from app.models.user import User #NOQA
from app.models.registration import Registration  # NOQA


sqlite_file_name = config.root_dir / "data/database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args, echo=True)


def init_database() -> None:
    ds_exists = os.path.isfile(sqlite_file_name)
    SQLModel.metadata.create_all(engine)
    if not ds_exists:
        f = Faker("it_IT")
        with Session(engine) as session:
            for i in range (10):
                event = Event(
                    title=f.sentence(nb_words=3),
                    description=f.description(nb_words=5),
                    date=f.date_time(),
                    location=f.location(nb_words=3))
                session.add(event)
            session.commit()
            for i in range(10):
                user = User(name=f.name(), email=f.email())
                session.add(user)
            session.commit()
            for i in range(10):
                registration = Registration(
                    username=f.user_name(), event_id=f.pyint(1,50))
                session.add(registration)
            session.commit()





def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
