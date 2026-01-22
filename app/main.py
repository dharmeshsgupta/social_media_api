from fastapi import FastAPI
from . import models
import sqlalchemy
from .database import engine
from fastapi.params import Depends
from .routers import post, user, auth, vote
from sqlalchemy.orm import Session
from .database import get_db
from .config import settings




print(settings.database_username)


# models.Base.metadata.create_all(bind=engine)


app = FastAPI()


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)




@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI application!"}

# @app.get("/sqlalchemy")
# def test_posts(db: Session = Depends(get_db)):
#     posts = db.query(models.Post).all()
#     print(posts)
#     return {"status": "successfull"}

# tittle str, content str

# @app.get("/posts/latest")
# def get_latest_post():
#     post = my_posts[len(my_posts)-1]
#     return {"detail": post}
