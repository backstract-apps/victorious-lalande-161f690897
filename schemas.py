from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    average_rating: Optional[float]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    average_rating: Optional[float]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    owner_id: Optional[int]=None
    make: Optional[str]=None
    model: Optional[str]=None
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None
    photo_url: Optional[str]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    owner_id: Optional[int]=None
    make: Optional[str]=None
    model: Optional[str]=None
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None
    photo_url: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Rides(BaseModel):
    driver_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    origin_coords: Optional[str]=None
    destination_coords: Optional[str]=None
    departure_time: Optional[Any]=None
    price_per_seat: Optional[float]=None
    status: Optional[str]=None


class ReadRides(BaseModel):
    driver_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    origin_coords: Optional[str]=None
    destination_coords: Optional[str]=None
    departure_time: Optional[Any]=None
    price_per_seat: Optional[float]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    ride_id: Optional[int]=None
    passenger_id: Optional[int]=None
    seats_booked: Optional[int]=None
    total_price: Optional[float]=None
    pickup_point: Optional[str]=None
    dropoff_point: Optional[str]=None
    status: Optional[str]=None


class ReadBookings(BaseModel):
    ride_id: Optional[int]=None
    passenger_id: Optional[int]=None
    seats_booked: Optional[int]=None
    total_price: Optional[float]=None
    pickup_point: Optional[str]=None
    dropoff_point: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    ride_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    subject_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReviews(BaseModel):
    ride_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    subject_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRides(BaseModel):
    driver_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    origin_coords: Optional[str]=None
    destination_coords: Optional[str]=None
    departure_time: Optional[str]=None
    price_per_seat: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    ride_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    subject_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: int = Field(...)
    ride_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    subject_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    owner_id: Optional[int]=None
    make: Optional[str]=None
    model: Optional[str]=None
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None
    photo_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    average_rating: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    phone_number: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    average_rating: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    ride_id: Optional[int]=None
    passenger_id: Optional[int]=None
    seats_booked: Optional[int]=None
    total_price: Optional[Any]=None
    pickup_point: Optional[str]=None
    dropoff_point: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    ride_id: Optional[int]=None
    passenger_id: Optional[int]=None
    seats_booked: Optional[int]=None
    total_price: Optional[Any]=None
    pickup_point: Optional[str]=None
    dropoff_point: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    make: Optional[str]=None
    model: Optional[str]=None
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None
    photo_url: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRidesId(BaseModel):
    id: int = Field(...)
    driver_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    origin_coords: Optional[str]=None
    destination_coords: Optional[str]=None
    departure_time: Optional[str]=None
    price_per_seat: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRidesIdQueryParams(BaseModel):
    """Query parameter validation for get_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRidesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
