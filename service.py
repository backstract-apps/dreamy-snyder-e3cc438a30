from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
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
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_company_culture(request: Request, db: Session):

    query = db.query(models.CompanyCulture)

    company_culture_all = query.all()
    company_culture_all = (
        [new_data.to_dict() for new_data in company_culture_all]
        if company_culture_all
        else company_culture_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_culture_all": company_culture_all},
    }
    return res


async def get_company_culture_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CompanyCulture)
    query = query.filter(and_(models.CompanyCulture.id == id))

    company_culture_one = query.first()

    company_culture_one = (
        (
            company_culture_one.to_dict()
            if hasattr(company_culture_one, "to_dict")
            else vars(company_culture_one)
        )
        if company_culture_one
        else company_culture_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_culture_one": company_culture_one},
    }
    return res


async def post_company_culture(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanyCulture,
):
    title: str = raw_data.title
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "image_url": image_url,
        "created_at_dt": created_at_dt,
    }
    new_company_culture = models.CompanyCulture(**record_to_be_added)
    db.add(new_company_culture)
    db.commit()
    # db.refresh(new_company_culture)
    company_culture_inserted_record = new_company_culture.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_culture_inserted_record": company_culture_inserted_record},
    }
    return res


async def put_company_culture_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompanyCultureId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    image_url: str = raw_data.image_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CompanyCulture)
    query = query.filter(and_(models.CompanyCulture.id == id))
    company_culture_edited_record = query.first()

    if company_culture_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "image_url": image_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(company_culture_edited_record, key, value)

        db.commit()

        # db.refresh(company_culture_edited_record)

        company_culture_edited_record = (
            company_culture_edited_record.to_dict()
            if hasattr(company_culture_edited_record, "to_dict")
            else vars(company_culture_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_culture_edited_record": company_culture_edited_record},
    }
    return res


async def delete_company_culture_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.CompanyCulture)
    query = query.filter(and_(models.CompanyCulture.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        company_culture_deleted = record_to_delete.to_dict()
    else:
        company_culture_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_culture_deleted": company_culture_deleted},
    }
    return res


async def get_company_perks(request: Request, db: Session):

    query = db.query(models.CompanyPerks)

    company_perks_all = query.all()
    company_perks_all = (
        [new_data.to_dict() for new_data in company_perks_all]
        if company_perks_all
        else company_perks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_perks_all": company_perks_all},
    }
    return res


async def get_company_perks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CompanyPerks)
    query = query.filter(and_(models.CompanyPerks.id == id))

    company_perks_one = query.first()

    company_perks_one = (
        (
            company_perks_one.to_dict()
            if hasattr(company_perks_one, "to_dict")
            else vars(company_perks_one)
        )
        if company_perks_one
        else company_perks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_perks_one": company_perks_one},
    }
    return res


async def post_company_perks(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanyPerks,
):
    title: str = raw_data.title
    description: str = raw_data.description
    icon_name: str = raw_data.icon_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "icon_name": icon_name,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_company_perks = models.CompanyPerks(**record_to_be_added)
    db.add(new_company_perks)
    db.commit()
    # db.refresh(new_company_perks)
    company_perks_inserted_record = new_company_perks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_perks_inserted_record": company_perks_inserted_record},
    }
    return res


async def put_company_perks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompanyPerksId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    icon_name: str = raw_data.icon_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CompanyPerks)
    query = query.filter(and_(models.CompanyPerks.id == id))
    company_perks_edited_record = query.first()

    if company_perks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "icon_name": icon_name,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(company_perks_edited_record, key, value)

        db.commit()

        # db.refresh(company_perks_edited_record)

        company_perks_edited_record = (
            company_perks_edited_record.to_dict()
            if hasattr(company_perks_edited_record, "to_dict")
            else vars(company_perks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_perks_edited_record": company_perks_edited_record},
    }
    return res


async def delete_company_perks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.CompanyPerks)
    query = query.filter(and_(models.CompanyPerks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        company_perks_deleted = record_to_delete.to_dict()
    else:
        company_perks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"company_perks_deleted": company_perks_deleted},
    }
    return res


async def get_applications(request: Request, db: Session):

    query = db.query(models.Applications)

    applications_all = query.all()
    applications_all = (
        [new_data.to_dict() for new_data in applications_all]
        if applications_all
        else applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_all": applications_all},
    }
    return res


async def get_applications_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    applications_one = query.first()

    applications_one = (
        (
            applications_one.to_dict()
            if hasattr(applications_one, "to_dict")
            else vars(applications_one)
        )
        if applications_one
        else applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_one": applications_one},
    }
    return res


async def post_applications(
    request: Request,
    db: Session,
    raw_data: schemas.PostApplications,
):
    job_id: Union[int, float] = raw_data.job_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    resume_url: str = raw_data.resume_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "job_id": job_id,
        "full_name": full_name,
        "resume_url": resume_url,
        "created_at_dt": created_at_dt,
    }
    new_applications = models.Applications(**record_to_be_added)
    db.add(new_applications)
    db.commit()
    # db.refresh(new_applications)
    applications_inserted_record = new_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_inserted_record": applications_inserted_record},
    }
    return res


async def put_applications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutApplicationsId,
):
    id: Union[int, float] = raw_data.id
    job_id: Union[int, float] = raw_data.job_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    resume_url: str = raw_data.resume_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "job_id": job_id,
            "full_name": full_name,
            "resume_url": resume_url,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(applications_edited_record, key, value)

        db.commit()

        # db.refresh(applications_edited_record)

        applications_edited_record = (
            applications_edited_record.to_dict()
            if hasattr(applications_edited_record, "to_dict")
            else vars(applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_edited_record": applications_edited_record},
    }
    return res


async def delete_applications_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applications_deleted = record_to_delete.to_dict()
    else:
        applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_deleted": applications_deleted},
    }
    return res


async def get_job_positions(request: Request, db: Session):

    query = db.query(models.JobPositions)

    job_positions_all = query.all()
    job_positions_all = (
        [new_data.to_dict() for new_data in job_positions_all]
        if job_positions_all
        else job_positions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_positions_all": job_positions_all},
    }
    return res


async def get_job_positions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.JobPositions)
    query = query.filter(and_(models.JobPositions.id == id))

    job_positions_one = query.first()

    job_positions_one = (
        (
            job_positions_one.to_dict()
            if hasattr(job_positions_one, "to_dict")
            else vars(job_positions_one)
        )
        if job_positions_one
        else job_positions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_positions_one": job_positions_one},
    }
    return res


async def post_job_positions(
    request: Request,
    db: Session,
    raw_data: schemas.PostJobPositions,
):
    title: str = raw_data.title
    department: str = raw_data.department
    description: str = raw_data.description
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "is_active": is_active,
        "department": department,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_job_positions = models.JobPositions(**record_to_be_added)
    db.add(new_job_positions)
    db.commit()
    # db.refresh(new_job_positions)
    job_positions_inserted_record = new_job_positions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_positions_inserted_record": job_positions_inserted_record},
    }
    return res


async def put_job_positions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutJobPositionsId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    department: str = raw_data.department
    description: str = raw_data.description
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.JobPositions)
    query = query.filter(and_(models.JobPositions.id == id))
    job_positions_edited_record = query.first()

    if job_positions_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "is_active": is_active,
            "department": department,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(job_positions_edited_record, key, value)

        db.commit()

        # db.refresh(job_positions_edited_record)

        job_positions_edited_record = (
            job_positions_edited_record.to_dict()
            if hasattr(job_positions_edited_record, "to_dict")
            else vars(job_positions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_positions_edited_record": job_positions_edited_record},
    }
    return res


async def delete_job_positions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.JobPositions)
    query = query.filter(and_(models.JobPositions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        job_positions_deleted = record_to_delete.to_dict()
    else:
        job_positions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_positions_deleted": job_positions_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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
