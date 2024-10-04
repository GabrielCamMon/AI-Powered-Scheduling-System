"""
This file handles the data persistence for the chainlit app.

It's compatible using SQLAlchemy ORM. So for simplicity, we'll use sqlite3!

Author: Simon
"""

from chainlit.data.base import BaseDataLayer
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, String, JSON, Boolean, Integer, ForeignKey, select
import uuid
from typing import Optional, Dict, List
import asyncio

Base = declarative_base()

# SQLAlchemy Models
class User(Base):
    __tablename__ = 'users'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    identifier = Column(String, unique=True, nullable=False)
    metadata_ = Column(JSON, nullable=False)
    createdAt = Column(String)

class Thread(Base):
    __tablename__ = 'threads'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    createdAt = Column(String)
    name = Column(String)
    userId = Column(String, ForeignKey('users.id', ondelete='CASCADE'))
    userIdentifier = Column(String)
    tags = Column(JSON)
    metadata_ = Column(JSON)

class Step(Base):
    __tablename__ = 'steps'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    threadId = Column(String, ForeignKey('threads.id'))
    parentId = Column(String, ForeignKey('steps.id'))
    disableFeedback = Column(Boolean, nullable=False)
    streaming = Column(Boolean, nullable=False)
    waitForAnswer = Column(Boolean)
    isError = Column(Boolean)
    metadata_ = Column(JSON)
    tags = Column(JSON)
    input = Column(String)
    output = Column(String)
    createdAt = Column(String)
    start = Column(String)
    end = Column(String)
    generation = Column(JSON)
    showInput = Column(String)
    language = Column(String)
    indent = Column(Integer)

class Element(Base):
    __tablename__ = 'elements'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    threadId = Column(String, ForeignKey('threads.id'))
    type = Column(String)
    url = Column(String)
    chainlitKey = Column(String)
    name = Column(String, nullable=False)
    display = Column(String)
    objectKey = Column(String)
    size = Column(String)
    page = Column(Integer)
    language = Column(String)
    forId = Column(String)
    mime = Column(String)

class Feedback(Base):
    __tablename__ = 'feedbacks'
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    forId = Column(String, nullable=False)
    threadId = Column(String, nullable=False)
    value = Column(Integer, nullable=False)
    comment = Column(String)

# Persisted Models (Assuming Pydantic models are defined elsewhere)
from models.schema import PersistedUser, PersistedThread, PersistedStep, PersistedElement, PersistedFeedback

class SQLiteDataLayer(BaseDataLayer):
    def __init__(self, db_url: str = "sqlite+aiosqlite:///./chainlit.db"):
        self.engine = create_async_engine(db_url, echo=False)
        self.async_session = sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )
        # Initialize the database
        asyncio.create_task(self.init_db())

    # define the abstract method build_debug_url
    def build_debug_url(self):
        return "sqlite+aiosqlite:///./chainlit.db"

    async def init_db(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    # User Methods
    async def get_user(self, identifier: str) -> Optional[PersistedUser]:
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.identifier == identifier)
            )
            user = result.scalars().first()
            if user:
                return PersistedUser(
                    id=user.id,
                    identifier=user.identifier,
                    metadata=user.metadata_,
                    createdAt=user.createdAt
                )
            return None

    async def create_user(self, user: PersistedUser) -> Optional[PersistedUser]:
        async with self.async_session() as session:
            new_user = User(
                identifier=user.identifier,
                metadata_=user.metadata,
                createdAt=user.createdAt or ""
            )
            session.add(new_user)
            await session.commit()
            await session.refresh(new_user)
            return PersistedUser(
                id=new_user.id,
                identifier=new_user.identifier,
                metadata=new_user.metadata_,
                createdAt=new_user.createdAt
            )

    # Feedback Methods
    async def upsert_feedback(self, feedback: PersistedFeedback) -> str:
        async with self.async_session() as session:
            existing_feedback = await session.get(Feedback, feedback.id)
            if existing_feedback:
                existing_feedback.value = feedback.value
                existing_feedback.comment = feedback.comment
            else:
                new_feedback = Feedback(
                    id=feedback.id,
                    forId=feedback.forId,
                    threadId=feedback.threadId,
                    value=feedback.value,
                    comment=feedback.comment
                )
                session.add(new_feedback)
            await session.commit()
            return feedback.id

    async def delete_feedback(self, feedback_id: str) -> bool:
        async with self.async_session() as session:
            feedback = await session.get(Feedback, feedback_id)
            if feedback:
                await session.delete(feedback)
                await session.commit()
                return True
            return False

    # Element Methods
    async def create_element(self, element_dict: Dict) -> None:
        async with self.async_session() as session:
            new_element = Element(**element_dict)
            session.add(new_element)
            await session.commit()

    async def get_element(self, thread_id: str, element_id: str) -> Optional[Dict]:
        async with self.async_session() as session:
            result = await session.execute(
                select(Element).where(
                    Element.threadId == thread_id,
                    Element.id == element_id
                )
            )
            element = result.scalars().first()
            if element:
                return {**element.__dict__, "_sa_instance_state": None}
            return None

    async def delete_element(self, element_id: str) -> None:
        async with self.async_session() as session:
            element = await session.get(Element, element_id)
            if element:
                await session.delete(element)
                await session.commit()

    # Step Methods
    async def create_step(self, step_dict: Dict) -> None:
        async with self.async_session() as session:
            new_step = Step(**step_dict)
            session.add(new_step)
            await session.commit()

    async def update_step(self, step_dict: Dict) -> None:
        async with self.async_session() as session:
            step = await session.get(Step, step_dict.get("id"))
            if step:
                for key, value in step_dict.items():
                    setattr(step, key, value)
                await session.commit()

    async def delete_step(self, step_id: str) -> None:
        async with self.async_session() as session:
            step = await session.get(Step, step_id)
            if step:
                await session.delete(step)
                await session.commit()

    # Thread Methods
    async def get_thread_author(self, thread_id: str) -> Optional[str]:
        async with self.async_session() as session:
            thread = await session.get(Thread, thread_id)
            if thread:
                return thread.userIdentifier
            return None

    async def delete_thread(self, thread_id: str) -> None:
        async with self.async_session() as session:
            thread = await session.get(Thread, thread_id)
            if thread:
                await session.delete(thread)
                await session.commit()

    async def list_threads(self, pagination: Dict, filters: Dict) -> List[PersistedThread]:
        async with self.async_session() as session:
            query = select(Thread)
            # Apply filters if any
            for key, value in filters.items():
                query = query.where(getattr(Thread, key) == value)
            # Apply pagination
            query = query.limit(pagination.get("limit", 10)).offset(pagination.get("offset", 0))
            result = await session.execute(query)
            threads = result.scalars().all()
            return [
                PersistedThread(
                    id=thread.id,
                    createdAt=thread.createdAt,
                    name=thread.name,
                    userId=thread.userId,
                    userIdentifier=thread.userIdentifier,
                    tags=thread.tags,
                    metadata=thread.metadata_
                ) for thread in threads
            ]

    async def get_thread(self, thread_id: str) -> Optional[PersistedThread]:
        async with self.async_session() as session:
            thread = await session.get(Thread, thread_id)
            if thread:
                return PersistedThread(
                    id=thread.id,
                    createdAt=thread.createdAt,
                    name=thread.name,
                    userId=thread.userId,
                    userIdentifier=thread.userIdentifier,
                    tags=thread.tags,
                    metadata=thread.metadata_
                )
            return None

    async def update_thread(
        self, 
        thread_id: str, 
        name: Optional[str] = None, 
        user_id: Optional[str] = None, 
        metadata: Optional[Dict] = None, 
        tags: Optional[List[str]] = None
    ) -> None:
        async with self.async_session() as session:
            thread = await session.get(Thread, thread_id)
            if thread:
                if name is not None:
                    thread.name = name
                if user_id is not None:
                    thread.userId = user_id
                if metadata is not None:
                    thread.metadata_ = metadata
                if tags is not None:
                    thread.tags = tags
                await session.commit()

    # User Session Methods
    async def delete_user_session(self, id: str) -> bool:
        # Implementation depends on how sessions are stored
        # Placeholder for actual session deletion logic
        return False