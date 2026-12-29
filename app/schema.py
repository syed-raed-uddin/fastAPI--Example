from pydantic import BaseModel,EmailStr
from datetime import datetime
from pydantic import conint

class Token (BaseModel):
    access_token:str
    token_type:str 

class TokenData(BaseModel):
    id: int | None = None

class usercreate (BaseModel):
    email :EmailStr
    password:str 

class userout(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime
    model_config = {
    "from_attributes": True}

class user_Login(BaseModel):
    email:EmailStr
    password:str

class postbase(BaseModel):
    title:str
    content:str
    published : bool = True

class postcreate(postbase):
    pass

class post(BaseModel):
    title:str
    content:str
    published : bool = True
    id:int 
    created_at:datetime
    owner_id :int
    owner : userout

    model_config = {
        "from_attributes": True
    }

class PostOut(BaseModel):
    Post:post
    votes:int

class Vote(BaseModel):
    post_id:int
    dir : conint(le=1) 