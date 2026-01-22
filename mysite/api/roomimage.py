from fastapi import HTTPException, Depends, APIRouter
from mysite.db.models import RoomImage
from mysite.db.schema import RoomImageInputSchema, RoomImageOutSchema
from mysite.db.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

roomimage_router = APIRouter(prefix='/roomimage', tags=['RoomImage'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@roomimage_router.post('/', response_model=RoomImageOutSchema)
async def create_roomimage(roomimage: RoomImageInputSchema, db: Session = Depends(get_db)):
    roomimage_db = RoomImage(**roomimage.dict())
    db.add(roomimage_db)
    db.commit()
    db.refresh(roomimage_db)
    return roomimage_db


@roomimage_router.get('/', response_model=List[RoomImageOutSchema])
async def list_roomimage(db: Session = Depends(get_db)):
    return db.query(RoomImage).all()


@roomimage_router.get("/{roomimage_id}", response_model=RoomImageOutSchema)
async def detail_roomimage(roomimage_id: int, db: Session = Depends(get_db)):
    roomimage = db.query(RoomImage).filter(RoomImage.id == roomimage_id).first()
    if not roomimage:
        raise HTTPException(detail='Мындай id жок', status_code=400)
    return roomimage


@roomimage_router.put('/{roomimage_id}')
async def update_roomimage(roomimage_id: int, roomimage: RoomImageInputSchema, db: Session = Depends(get_db)):
    roomimage_db = db.query(RoomImage).filter(RoomImage.id == roomimage_id).first()
    if not roomimage_db:
        raise HTTPException(detail='Мындай id жок', status_code=400)

    for roomimage_key, roomimage_value in roomimage.dict().items():
        setattr(roomimage_db, roomimage_key, roomimage_value)

    db.commit()
    db.refresh(roomimage_db)
    return {'massage': 'Сүрөт озгорулду'}


@roomimage_router.delete('/{roomimage_id}', response_model=dict)
async def delete_roomimage(roomimage_id: int, db: Session = Depends(get_db)):
    roomimage_db = db.query(RoomImage).filter(RoomImage.id == roomimage_id).first()
    if not roomimage_db:
        raise HTTPException(detail='Мындай id жок', status_code=400)

    db.delete(roomimage_db)
    db.commit()
    return {'massege': 'Сүрөт удалить болду'}
