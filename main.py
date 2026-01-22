# This is a sample Python script.

from fastapi import FastAPI
from unicodedata import category
from mysite.admin.setup import  setup_admin
from  mysite.api import user, service, room,roomimage,review,hotel,hotelimage,country,city,booking,auth
import  uvicorn


store_app = FastAPI(title='Booking Fastapi')
store_app.include_router(user.user_router)
store_app.include_router(auth.auth_router)
store_app.include_router(booking.booking_router)
store_app.include_router(city.city_router)
store_app.include_router(country.country_router)
store_app.include_router(hotel.hotel_router)
store_app.include_router(hotelimage.hotelimage_router)
store_app.include_router(review.review_router)
store_app.include_router(room.room_router)
store_app.include_router(roomimage.roomimage_router)
store_app.include_router(service.service_router)
setup_admin(store_app)



if __name__ == '__main__':
    uvicorn.run(store_app , host='127.0.0.1', port=8005)