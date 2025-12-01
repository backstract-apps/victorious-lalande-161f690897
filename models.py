from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    average_rating = Column(Float, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_id = Column(Integer, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    license_plate = Column(String, primary_key=False )
    vehicle_type = Column(String, primary_key=False )
    photo_url = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Rides(Base):
    __tablename__ = 'rides'
    id = Column(Integer, primary_key=True, autoincrement=True )
    driver_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    origin_coords = Column(String, primary_key=False )
    destination_coords = Column(String, primary_key=False )
    departure_time = Column(DateTime, primary_key=False )
    price_per_seat = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )


class Bookings(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ride_id = Column(Integer, primary_key=False )
    passenger_id = Column(Integer, primary_key=False )
    seats_booked = Column(Integer, primary_key=False )
    total_price = Column(Float, primary_key=False )
    pickup_point = Column(String, primary_key=False )
    dropoff_point = Column(String, primary_key=False )
    status = Column(String, primary_key=False )


class Reviews(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ride_id = Column(Integer, primary_key=False )
    reviewer_id = Column(Integer, primary_key=False )
    subject_id = Column(Integer, primary_key=False )
    rating = Column(Integer, primary_key=False )
    comment = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


