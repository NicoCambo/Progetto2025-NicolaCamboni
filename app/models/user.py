from sqlmodel import SQLModel, Field

class UserBase(SQLModel):
    name: str
    email: str

class User(UserBase, table=True):
    username: str = Field (primary_key=True)

class UserCreate(UserBase):
    username: str

class UserPublic(UserBase):
    username: str