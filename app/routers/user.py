from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from .. import models,schema,utils
from sqlalchemy. orm import Session
from ..database import get_db

router=APIRouter(prefix="/users",tags=["Users"])



@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.userout)
def user_create(user : schema.usercreate , db: Session = Depends(get_db)):
    new_user = models.User (**user.model_dump())
    #hashing the password 
    hashed_password=utils.hash(user.password)
    new_user.password=hashed_password
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}",response_model=schema.userout)
def get_user(id:int,db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id==id).first()
    if user==None :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return user
    