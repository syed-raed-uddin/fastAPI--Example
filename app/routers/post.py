from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from .. import models,schema,oauth2
from sqlalchemy. orm import Session
from ..database import get_db
from pydantic import BaseModel
from typing import Optional
from sqlalchemy import func

router=APIRouter(prefix="/posts",tags=["posts"])





@router.get("/",response_model=list[schema.PostOut])
def get_post(db: Session = Depends(get_db),current_user : int =Depends(oauth2.get_current_user),limit:int=10,skip:int=0,
             search:Optional[str]=""):
    # cursor.execute("""SELECT *from post""")
    # post=cursor.fetchall()
    print(limit)
    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    results = (db.query(models.Post, func.count(models.Vote.post_id).label("votes"))
        .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
        .group_by(models.Post.id)).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    return results

class post(BaseModel):
    title:str
    content:str
    published : bool = True




@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.post)
def create_post(post:schema.postcreate,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
#    cursor.execute("""INSERT INTO post (title,content,published) VALUES(%s,%s,%s) RETURNING * """,(post.title,post.content,post.published))
#    new_post=cursor.fetchone()
#    conn.commit()
    # new_post=models.Post(title=post.title,content= post.content,published = post.published)
    print(current_user.email)
    new_post=models.Post(owner_id=current_user.id,**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


    
@router.get("/{id}",response_model=schema.PostOut)
def get_post(id:int,response:Response,db: Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM post WHERE id=%s""",(str(id),))
    # post = cursor.fetchone()
    post= (db.query(models.Post, func.count(models.Vote.post_id).label("votes"))
        .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
        .group_by(models.Post.id)).filter(models.Post.id==id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} is not found, plz keep trying dawg ")
        #we have replace the below two lines with the single one here 
        #response.status_code=status.HTTP_404_NOT_FOUND
        #return {"message":f"post with id:{id} is not found, plz keep trying dawg "}
        # print(post)
  
    return post



@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute(""" delete from post where id =%s returning*""",(str(id),))
    # deleted_post = cursor.fetchone()
    # conn.commit()
    deleted_post_query=db.query(models.Post).filter(models.Post.id==id)
    delete_post=deleted_post_query.first()

   
    if deleted_post_query.first()== None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"keep trying dawg, the id {id} you entered doent exists")
    if delete_post.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="how can you delete someone post dawg , sorry i will not permit this kinda shit")
    deleted_post_query.delete(synchronize_session=False)
    db.commit()
   
    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}",response_model=schema.post)
def update_post(id:  int,updated_post:  schema.postcreate,db: Session = Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    # cursor.execute(""" update from post set titile =%s,content=%s,published =%s returning *""",(post.title ,post.content,post.published))
    # updated_post=cursor.fetchone()
    post_query= db.query(models.Post).filter(models.Post.id==id)
    post=post_query.first()

    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"keep trying dawg, the id {id} you entered doent exists")
    if post.id!=current_user.id:
        raise HTTPException (status_code=status.HTTP_403_FORBIDDEN,detail="you cannot do this action")
    post_query.update(updated_post.model_dump(),synchronize_session=False)
    db.commit()
    return post_query.first()   