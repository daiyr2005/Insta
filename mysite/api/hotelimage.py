from fastapi import HTTPException, Depends, APIRouter
from mysite.db.models import HotelImage
from mysite.db.schema import HotelImageInputSchema, HotelImageOutSchema
from mysite.db.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

hotelimage_router = APIRouter(prefix='/hotelimage', tags=['HotelImage'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@hotelimage_router.post('/', response_model=HotelImageOutSchema)
async def create_hotelimage(hotelimage: HotelImageInputSchema, db: Session = Depends(get_db)):
    hotelimage_db = HotelImage(**hotelimage.dict())
    db.add(hotelimage_db)
    db.commit()
    db.refresh(hotelimage_db)
    return hotelimage_db


@hotelimage_router.get('/', response_model=List[HotelImageOutSchema])
async def list_hotelimage(db: Session = Depends(get_db)):
    return db.query(HotelImage).all()


@hotelimage_router.get("/{hotelimage_id}", response_model=HotelImageOutSchema)
async def detail_hotelimage(hotelimage_id: int, db: Session = Depends(get_db)):
    hotelimage = db.query(HotelImage).filter(HotelImage.id == hotelimage_id).first()
    if not hotelimage:
        raise HTTPException(detail='Мындай id жок', status_code=400)
    return hotelimage


@hotelimage_router.put('/{hotelimage_id}')
async def update_hotelimage(hotelimage_id: int, hotelimage: HotelImageInputSchema, db: Session = Depends(get_db)):
    hotelimage_db = db.query(HotelImage).filter(HotelImage.id == hotelimage_id).first()
    if not hotelimage_db:
        raise HTTPException(detail='Мындай id жок', status_code=400)

    for hotelimage_key, hotelimage_value in hotelimage.dict().items():
        setattr(hotelimage_db, hotelimage_key, hotelimage_value)

    db.commit()
    db.refresh(hotelimage_db)
    return {'massage': 'Сүрөт озгорулду'}


@hotelimage_router.delete('/{hotelimage_id}', response_model=dict)
async def delete_hotelimage(hotelimage_id: int, db: Session = Depends(get_db)):
    hotelimage_db = db.query(HotelImage).filter(HotelImage.id == hotelimage_id).first()
    if not hotelimage_db:
        raise HTTPException(detail='Мындай id жок', status_code=400)

    db.delete(hotelimage_db)
    db.commit()
    return {'massege': 'Сүрөт удалить болду'}

