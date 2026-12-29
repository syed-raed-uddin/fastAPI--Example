from fastapi import FastAPI,Depends,status,Response,APIRouter,HTTPException
from .. import database,schema,models,utils,oauth2
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
router = APIRouter(tags=["Authentication"])

#auth2passwordrequestform store info as in the from of dictionary 
#{
# "username" :"syed" 
# "password":"asdfv"
#}


@router.post("/login/",response_model=schema.Token)
def login(user_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user = db.query(models.User). filter(models.User.email == user_credentials.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=("TRY AGAIN dawg!"))
    if not utils.verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid Credentials")
    #creating a token 
    access_token=oauth2.create_access_token(data={"user_id":user.id})
    #returning a token 
    return {"access_token":access_token,"token_type":"bearer"}