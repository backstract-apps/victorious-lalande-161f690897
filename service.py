from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_rides_id(db: Session, id: int):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    rides_one = query.first()

    rides_one = (
        (rides_one.to_dict() if hasattr(rides_one, "to_dict") else vars(rides_one))
        if rides_one
        else rides_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_one": rides_one},
    }
    return res


async def post_rides(db: Session, raw_data: schemas.PostRides):
    driver_id: int = raw_data.driver_id
    vehicle_id: int = raw_data.vehicle_id
    origin_coords: str = raw_data.origin_coords
    destination_coords: str = raw_data.destination_coords
    departure_time: str = convert_to_datetime(raw_data.departure_time)
    price_per_seat: float = raw_data.price_per_seat
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "driver_id": driver_id,
        "vehicle_id": vehicle_id,
        "origin_coords": origin_coords,
        "departure_time": departure_time,
        "price_per_seat": price_per_seat,
        "destination_coords": destination_coords,
    }
    new_rides = models.Rides(**record_to_be_added)
    db.add(new_rides)
    db.commit()
    db.refresh(new_rides)
    rides_inserted_record = new_rides.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_inserted_record": rides_inserted_record},
    }
    return res


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    ride_id: int = raw_data.ride_id
    reviewer_id: int = raw_data.reviewer_id
    subject_id: int = raw_data.subject_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "ride_id": ride_id,
        "created_at": created_at,
        "subject_id": subject_id,
        "reviewer_id": reviewer_id,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    ride_id: int = raw_data.ride_id
    reviewer_id: int = raw_data.reviewer_id
    subject_id: int = raw_data.subject_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "ride_id": ride_id,
            "created_at": created_at,
            "subject_id": subject_id,
            "reviewer_id": reviewer_id,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()
        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    owner_id: int = raw_data.owner_id
    make: str = raw_data.make
    model: str = raw_data.model
    license_plate: str = raw_data.license_plate
    vehicle_type: str = raw_data.vehicle_type
    photo_url: str = raw_data.photo_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "model": model,
        "owner_id": owner_id,
        "photo_url": photo_url,
        "created_at": created_at,
        "vehicle_type": vehicle_type,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    average_rating: float = raw_data.average_rating
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "is_verified": is_verified,
        "phone_number": phone_number,
        "password_hash": password_hash,
        "average_rating": average_rating,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    average_rating: float = raw_data.average_rating
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "is_verified": is_verified,
            "phone_number": phone_number,
            "password_hash": password_hash,
            "average_rating": average_rating,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    ride_id: int = raw_data.ride_id
    passenger_id: int = raw_data.passenger_id
    seats_booked: int = raw_data.seats_booked
    total_price: float = raw_data.total_price
    pickup_point: str = raw_data.pickup_point
    dropoff_point: str = raw_data.dropoff_point
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "ride_id": ride_id,
        "total_price": total_price,
        "passenger_id": passenger_id,
        "pickup_point": pickup_point,
        "seats_booked": seats_booked,
        "dropoff_point": dropoff_point,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    ride_id: int = raw_data.ride_id
    passenger_id: int = raw_data.passenger_id
    seats_booked: int = raw_data.seats_booked
    total_price: float = raw_data.total_price
    pickup_point: str = raw_data.pickup_point
    dropoff_point: str = raw_data.dropoff_point
    status: str = raw_data.status

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "ride_id": ride_id,
            "total_price": total_price,
            "passenger_id": passenger_id,
            "pickup_point": pickup_point,
            "seats_booked": seats_booked,
            "dropoff_point": dropoff_point,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_rides(db: Session):

    query = db.query(models.Rides)

    rides_all = query.all()
    rides_all = (
        [new_data.to_dict() for new_data in rides_all] if rides_all else rides_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_all": rides_all},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    make: str = raw_data.make
    model: str = raw_data.model
    license_plate: str = raw_data.license_plate
    vehicle_type: str = raw_data.vehicle_type
    photo_url: str = raw_data.photo_url
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "model": model,
            "owner_id": owner_id,
            "photo_url": photo_url,
            "created_at": created_at,
            "vehicle_type": vehicle_type,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def put_rides_id(db: Session, raw_data: schemas.PutRidesId):
    id: int = raw_data.id
    driver_id: int = raw_data.driver_id
    vehicle_id: int = raw_data.vehicle_id
    origin_coords: str = raw_data.origin_coords
    destination_coords: str = raw_data.destination_coords
    departure_time: str = convert_to_datetime(raw_data.departure_time)
    price_per_seat: float = raw_data.price_per_seat
    status: str = raw_data.status

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))
    rides_edited_record = query.first()

    if rides_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "driver_id": driver_id,
            "vehicle_id": vehicle_id,
            "origin_coords": origin_coords,
            "departure_time": departure_time,
            "price_per_seat": price_per_seat,
            "destination_coords": destination_coords,
        }.items():
            setattr(rides_edited_record, key, value)

        db.commit()
        db.refresh(rides_edited_record)

        rides_edited_record = (
            rides_edited_record.to_dict()
            if hasattr(rides_edited_record, "to_dict")
            else vars(rides_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_edited_record": rides_edited_record},
    }
    return res


async def delete_rides_id(db: Session, id: int):

    query = db.query(models.Rides)
    query = query.filter(and_(models.Rides.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rides_deleted = record_to_delete.to_dict()
    else:
        rides_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rides_deleted": rides_deleted},
    }
    return res


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res
