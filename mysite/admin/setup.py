from .views import UserProfileAdmin, CityAdmin, CountryAdmin, RoomAdmin, HotelAdmin,ServiceAdmin, ReviewAdmin, RefreshTokenAdmin
from  fastapi import FastAPI
from sqladmin import Admin
from mysite.db.db import engine



def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(RefreshTokenAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(CountryAdmin)
    admin.add_view(HotelAdmin)
    admin.add_view(RoomAdmin)
    admin.add_view(ServiceAdmin)
    admin.add_view(ReviewAdmin)
