import sys
sys.path.append("..")

from typing import Annotated
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Path, Form, Request
from starlette import status
from ..models import Todos, Users
from ..database import SessionLocal, engine
from .auth import get_current_user, bcrypt_context, verify_password, get_password_hash
from passlib.context import CryptContext

from starlette.responses import RedirectResponse
from ..import models

from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

models.Base.metadata.create_all(bind=engine)
templates = Jinja2Templates(directory="TodoApp/templates")
bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated='auto')


router = APIRouter(
    prefix='/users',
    tags=['user'],
    responses={404: {"description": "Not found"}}
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[SessionLocal, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]


class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)


@router.get('/', status_code=status.HTTP_200_OK)
async def get_user(request: Request, user: user_dependency, db: db_dependency):
    user = await get_current_user(request.cookies.get('access_token'))
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    return db.query(Users).filter(Users.id == user.get('id')).first()

@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(user: user_dependency, db: db_dependency, user_verification: UserVerification):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    user_model = db.query(Users).filter(Users.id == user.get('id')).first()

    if not bcrypt_context.verify(user_verification.password, user_model.hashed_password):
        raise HTTPException(status_code=401, detail='Error on password change')
    user_model.hashed_password = bcrypt_context.hash(user_verification.new_password)
    db.add(user_model)
    db.commit()

@router.put("/phonenumber/{phone_number}", status_code=status.HTTP_204_NO_CONTENT)
async def change_phone_number(user: user_dependency, db: db_dependency, phone_number: str):
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')

    user_model = db.query(Users).filter(Users.id == user.get('id')).first()
    user_model.phone_number = phone_number

    db.add(user_model)
    db.commit()


# @router.get("/edit-password", response_class=HTMLResponse)
# async def render_edit_password_page(request: Request):
#     print(request.cookies.get("access_token"))
#     user = await get_current_user(request.cookies.get("access_token"))
#     return templates.TemplateResponse(
#         "edit-user-password.html",
#         {"request": request, "user": user, "msg": ""}
#     )

@router.get("/edit-password", response_class=HTMLResponse)
async def render_edit_password_page(request: Request):

    token = request.cookies.get('access_token')

    user = await get_current_user(token)
    

    return templates.TemplateResponse(
    request=request,
    name="edit-user-password.html",
    context={
        "request": request,
        "user": user,
        "msg": ""
        }   
    )

@router.post("/edit-password", response_class=HTMLResponse)
async def user_password_change(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    password2: str = Form(...),
    db: Session = Depends(get_db),
):
    
    token = request.cookies.get('access_token')
    user = await get_current_user(token)
    
    user_data = db.query(models.Users).filter(
        models.Users.username == username
    ).first()

    msg = "Invalid username or password"

    if user_data and verify_password(password, user_data.hashed_password):
        user_data.hashed_password = get_password_hash(password2)
        db.commit()
        msg = "Password updated"

    return templates.TemplateResponse(
    request=request,
    name="edit-user-password.html",
    context={
        "request": request,
        "user": user,
        "msg": msg
    }
)