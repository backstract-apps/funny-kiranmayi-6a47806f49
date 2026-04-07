from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    gender: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    religion: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    gender: Optional[str]=None
    date_of_birth_dt: Optional[Any]=None
    religion: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Connections(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadConnections(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    connection_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    connection_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    gender: Optional[str]=None
    date_of_birth_dt: Optional[str]=None
    religion: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    gender: Optional[str]=None
    date_of_birth_dt: Optional[str]=None
    religion: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConnections(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConnectionsId(BaseModel):
    id: Union[int, float] = Field(...)
    sender_id: Optional[Union[int, float]]=None
    receiver_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    connection_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    connection_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConnectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_connections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
