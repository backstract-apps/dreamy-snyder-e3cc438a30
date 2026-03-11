from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class JobPositions(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadJobPositions(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    resume_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    resume_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CompanyPerks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCompanyPerks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CompanyCulture(BaseModel):
    title: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCompanyCulture(BaseModel):
    title: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCompanyCulture(BaseModel):
    title: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompanyCultureId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    image_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompanyPerks(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompanyPerksId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    description: Optional[str]=None
    icon_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    resume_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsId(BaseModel):
    id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    resume_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobPositions(BaseModel):
    title: Optional[str]=None
    department: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobPositionsId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    department: Optional[str]=None
    description: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCompanyCultureIdQueryParams(BaseModel):
    """Query parameter validation for get_company_culture_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompanyCultureIdQueryParams(BaseModel):
    """Query parameter validation for delete_company_culture_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCompanyPerksIdQueryParams(BaseModel):
    """Query parameter validation for get_company_perks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompanyPerksIdQueryParams(BaseModel):
    """Query parameter validation for delete_company_perks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetJobPositionsIdQueryParams(BaseModel):
    """Query parameter validation for get_job_positions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJobPositionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_job_positions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
