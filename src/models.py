"""
Database models for the Mergington High School API
"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    schedule = Column(String)
    max_participants = Column(Integer)

    # Relationship to registrations
    registrations = relationship("Registration", back_populates="activity", cascade="all, delete-orphan")

    def to_dict(self):
        """Convert activity to dictionary with participants list"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "schedule": self.schedule,
            "max_participants": self.max_participants,
            "participants": [reg.email for reg in self.registrations]
        }


class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True)
    activity_id = Column(Integer, ForeignKey("activities.id"))
    email = Column(String, index=True)

    # Relationship back to activity
    activity = relationship("Activity", back_populates="registrations")
