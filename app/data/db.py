from sqlmodel import create_engine, SQLModel, Session
from typing import Annotated
from fastapi import Depends
import os
from faker import Faker
from app.config import config
from app.models.event import Event,EventCreate #NOQA
from app.models.user import User,UserCreate #NOQA
from app.models.registration import Registration #NOQA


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
            events_list = []
            for i in range (10):
                event = EventCreate(
                    title=f.sentence(nb_words=3),
                    description=f.sentence(nb_words=5),
                    date=f.date_time(),
                    location=f.city())
                validate_event = Event.model_validate(event)
                session.add(validate_event)
                events_list.append(validate_event)
            session.commit()
            users_list = []
            for i in range(10):
                user = UserCreate(name=f.name(), email=f.email(), username=f.user_name())
                validate_user = User.model_validate(user)
                session.add(validate_user)
                users_list.append(validate_user)
            session.commit()
            for i in range(10):
                event_registration = events_list[i]
                user_registration = users_list[i]
                registration = Registration(username=user_registration.username, event_id=event_registration.id)
                session.add(registration)
            session.commit()





def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
