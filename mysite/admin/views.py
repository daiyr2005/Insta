from pydantic.json_schema import model_json_schema

from  mysite.db.models import *
from  sqladmin import  ModelView


class UserProfileAdmin(ModelView, model = UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.id, Hotel.hotel_name]

class RoomAdmin(ModelView, model=Room):
    column_list = [Room.id, Room.room_number]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name]

class CountryAdmin(ModelView, model=Country):
    column_list = [Country.id, Country.country_name]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.text]

class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id, Service.service_name]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token]


