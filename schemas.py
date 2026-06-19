from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Messages(BaseModel):
    sender_name: str
    sender_email: str
    body: str
    is_read: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    sender_name: str
    sender_email: str
    body: str
    is_read: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    title: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    location: Optional[str]=None
    booking_embed_url: Optional[str]=None
    notification_email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: str
    title: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    location: Optional[str]=None
    booking_embed_url: Optional[str]=None
    notification_email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SocialLinks(BaseModel):
    platform: str
    url: str
    icon_key: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSocialLinks(BaseModel):
    platform: str
    url: str
    icon_key: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostSocialLinks(BaseModel):
    platform: str = Field(..., max_length=50)
    url: str = Field(..., max_length=100)
    icon_key: Optional[str]=None
    display_order: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSocialLinksId(BaseModel):
    id: str = Field(..., max_length=100)
    platform: str = Field(..., max_length=50)
    url: str = Field(..., max_length=100)
    icon_key: Optional[str]=None
    display_order: Optional[int]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    sender_name: str = Field(..., max_length=255)
    sender_email: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    sender_name: str = Field(..., max_length=255)
    sender_email: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    is_read: Optional[int]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    name: str = Field(..., max_length=255)
    title: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    location: Optional[str]=None
    booking_embed_url: Optional[str]=None
    notification_email: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    name: str = Field(..., max_length=255)
    title: Optional[str]=None
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    location: Optional[str]=None
    booking_embed_url: Optional[str]=None
    notification_email: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSocialLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_social_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSocialLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_social_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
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
