"""
SQLAlchemy ORM models mapping to the MySQL schema.
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(500))
    authors = Column(Text)
    abstract = Column(Text)
    full_text = Column(Text)
    upload_date = Column(DateTime, server_default=func.now())
    file_path = Column(String(255))

    analyses = relationship("Analysis", back_populates="paper", cascade="all, delete-orphan")
    chats = relationship("ChatHistory", back_populates="paper", cascade="all, delete-orphan")


class Analysis(Base):
    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    paper_id = Column(Integer, ForeignKey("papers.id"))
    summary = Column(Text)
    key_points = Column(Text)
    methodology = Column(Text)
    keywords = Column(Text)

    paper = relationship("Paper", back_populates="analyses")


class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    paper_id = Column(Integer, ForeignKey("papers.id"))
    question = Column(Text)
    answer = Column(Text)
    created_at = Column(DateTime, server_default=func.now())

    paper = relationship("Paper", back_populates="chats")
