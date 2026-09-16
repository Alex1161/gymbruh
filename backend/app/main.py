import os

from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://gymbruh:gymbruh@localhost:5432/gymbruh",
)


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))


engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

app = FastAPI()


class UserCreate(BaseModel):
    name: str


class UserResponse(BaseModel):
    id: int
    name: str


@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    new_user = User(name=user.name)
    with Session(engine) as session:
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user


@app.get("/users", response_model=list[UserResponse])
def list_users():
    with Session(engine) as session:
        return session.scalars(select(User).order_by(User.id)).all()


@app.get("/")
async def root():
    return {"hello": "world", "app": "gymbruh"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("gymbruh.main:app", host="0.0.0.0", port=8000, reload=True)
