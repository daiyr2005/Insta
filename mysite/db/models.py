from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase
from sqlalchemy import Integer, String, Date, DateTime, Text, Boolean, ForeignKey, SmallInteger, Numeric, Table, Column
from typing import Optional, List
from datetime import date, datetime
from enum import Enum as PyEnum
from passlib.hash import bcrypt


class Base(DeclarativeBase):
    pass


class UserRoleChoice(str, PyEnum):
    client = 'client'
    owner = 'owner'


class RoomTypeChoice(str, PyEnum):
    standart = 'стандарт'
    family = 'семейный'
    single = 'одноместный'
    lux = 'люкс'


class RoomStatusChoice(str, PyEnum):
    free = 'Свободно'
    busy = 'Занято'
    service = 'На обслуживании'





class Country(Base):
    __tablename__ = 'countries'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_name: Mapped[str] = mapped_column(String(30), unique=True)

    cities: Mapped[List['City']] = relationship(back_populates='country', cascade='all, delete-orphan')
    hotels: Mapped[List['Hotel']] = relationship(back_populates='country', cascade='all, delete-orphan')
    users: Mapped[List['UserProfile']] = relationship(back_populates='country', cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.country_name}'


class UserProfile(Base):
    __tablename__ = 'user_profiles'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    first_name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    password: Mapped[str] = mapped_column(String)
    photo: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey('countries.id'), nullable=True)
    age: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)
    phone_number: Mapped[str| None] = mapped_column(String, nullable=True)
    user_role: Mapped[UserRoleChoice] = mapped_column(String(16), default=UserRoleChoice.client)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=True)

    country: Mapped[Optional['Country']] = relationship(back_populates='users')
    hotels: Mapped[List['Hotel']] = relationship(back_populates='owner', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship(back_populates='user', cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_token:Mapped[List['RefreshToken']] = relationship( back_populates="token_user",  cascade="all, delete-orphan")

    def set_passwords(self, password: str):
        self.password = bcrypt.hash(password)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'




class RefreshToken(Base):
    __tablename__ = "refresh_token"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("user_profiles.id"))
    token_user: Mapped["UserProfile"] = relationship(UserProfile,back_populates="user_token")
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'{self.token}'


class City(Base):
    __tablename__ = 'cities'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_image: Mapped[str] = mapped_column(String)
    city_name: Mapped[str] = mapped_column(String(30))
    country_id: Mapped[int] = mapped_column(ForeignKey('countries.id'))

    country: Mapped['Country'] = relationship(back_populates='cities')
    hotels: Mapped[List['Hotel']] = relationship(back_populates='city', cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.city_name}'


class Service(Base):
    __tablename__ = 'services'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_image: Mapped[str] = mapped_column(String)
    service_name: Mapped[str] = mapped_column(String(50), unique=True)

    hotels:Mapped[List['Hotel']] = relationship(back_populates='services', cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.service_name}'


class Hotel(Base):
    __tablename__ = 'hotels'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(100))
    street: Mapped[str] = mapped_column(String(100))
    postal_code: Mapped[int] = mapped_column(Integer, unique=True)
    city_id: Mapped[int] = mapped_column(ForeignKey('cities.id'))
    country_id: Mapped[int] = mapped_column(ForeignKey('countries.id'))
    hotel_stars: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)
    hotel_video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    servic_id:Mapped[int] = mapped_column(ForeignKey('services.id'))

    city: Mapped['City'] = relationship(back_populates='hotels')
    country: Mapped['Country'] = relationship(back_populates='hotels')
    owner: Mapped['UserProfile'] = relationship(back_populates='hotels')

    services: Mapped[List['Service']] = relationship( back_populates='hotels')
    hotel_images: Mapped[List['HotelImage']] = relationship(back_populates='hotel', cascade='all, delete-orphan')
    rooms: Mapped[List['Room']] = relationship(back_populates='hotel', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship(back_populates='hotel', cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship(back_populates='hotel', cascade='all, delete-orphan')

    def get_avg_rating(self):
        if not self.reviews:
            return 0
        total = sum(review.stars for review in self.reviews)
        return round(total / len(self.reviews), 1)

    def get_count_people(self):
        return len(self.reviews)

    def __repr__(self):
        return f'{self.hotel_name}'


class HotelImage(Base):
    __tablename__ = 'hotel_images'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    image: Mapped[str] = mapped_column(String)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotels.id'))

    hotel: Mapped['Hotel'] = relationship(back_populates='hotel_images')


class Room(Base):
    __tablename__ = 'rooms'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotels.id'))
    room_number: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[str] = mapped_column(String(20))
    price: Mapped[float] = mapped_column(Numeric(10, 2))
    description: Mapped[str] = mapped_column(Text)
    room_status: Mapped[str] = mapped_column(String(20), default='Свободно')

    hotel: Mapped['Hotel'] = relationship(back_populates='rooms')
    room_images: Mapped[List['RoomImage']] = relationship(back_populates='room', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship(back_populates='room', cascade='all, delete-orphan')


    def __repr__(self):
        return f'{self.room_number}'


class RoomImage(Base):
    __tablename__ = 'room_images'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('rooms.id'))
    image: Mapped[str] = mapped_column(String)

    room: Mapped['Room'] = relationship(back_populates='room_images')


class Booking(Base):
    __tablename__ = 'bookings'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotels.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('rooms.id'))
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped['UserProfile'] = relationship(back_populates='bookings')
    hotel: Mapped['Hotel'] = relationship(back_populates='bookings')
    room: Mapped['Room'] = relationship(back_populates='bookings')


class Review(Base):
    __tablename__ = 'reviews'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profiles.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotels.id'))
    stars: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    user: Mapped['UserProfile'] = relationship(back_populates='reviews')
    hotel: Mapped['Hotel'] = relationship(back_populates='reviews')


    def __repr__(self):
        return f'{self.text}'