from  pydantic import  BaseModel, EmailStr
from typing import Optional
from  datetime import date, datetime
from .models import UserRoleChoice, RoomTypeChoice, RoomStatusChoice



class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email:EmailStr
    password:str
    photo:str
    age: Optional[int]
    phone_namber: Optional[int]
    country_id:int



class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email:EmailStr
    password:str
    photo:str
    age: Optional[int]
    phone_namber: Optional[int]
    country_id:int
    user_role: UserRoleChoice
    date_registered: date
    is_active: bool

class UserLoginSchema(BaseModel):
    username: str
    password: str
    user_role: str




class CountryInputSchema(BaseModel):
    country_name: str
    country_image: Optional[str]


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: Optional[str]





class CityInputSchema(BaseModel):
    city_name: str
    city_image: str
    country_id: int


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: int



class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str


class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str




class HotelImageInputSchema(BaseModel):
    image: str
    hotel_id: int


class HotelImageOutSchema(BaseModel):
    id: int
    image: str
    hotel_id: int




class RoomImageInputSchema(BaseModel):
    image: str
    room_id: int


class RoomImageOutSchema(BaseModel):
    id: int
    image: str
    room_id: int







class RoomSchema(BaseModel):
    hotel_id: int
    room_number: int
    room_type: str
    price: int
    description: str
    room_status: RoomStatusChoice


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    room_type: str
    price: int
    description: str
    room_status: RoomStatusChoice







class HotelInputSchema(BaseModel):
    hotel_name: str
    street: str
    postal_code: int
    city_id: int
    country_id: int
    hotel_stars: Optional[int]
    hotel_video: Optional[str]
    description: str
    owner_id: int


class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    street: str
    postal_code: int
    city_id: int
    country_id: int
    hotel_stars: Optional[int]
    hotel_video: Optional[str]
    description: str
    owner_id: int








class BookingInputSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: Optional[date]


class BookingOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    room_id: int
    check_in: date
    check_out: Optional[date]
    create_date: datetime


class ReviewSchema(BaseModel):
    text: str
    stars: int
    user_id: int
    hotel_id: int


class ReviewOutSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    text: str
    stars: int
    created_date: date
