from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import models
import schemas
import crud
import utils
import oauth2

from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# =====================================================
# REGISTER
# =====================================================

@router.post(
    "/register",
    response_model=schemas.UserResponse
)
def register(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = crud.get_user_by_email(
        db,
        user.email
    )

    if existing_user:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already exists"
        )

    return crud.create_user(
        db,
        user
    )


# =====================================================
# LOGIN
# =====================================================

@router.post("/login")
def login(

    user_credentials: OAuth2PasswordRequestForm = Depends(),

    db: Session = Depends(get_db)

):

    user = crud.get_user_by_email(

        db,

        user_credentials.username

    )

    if not user:

        raise HTTPException(

            status_code=status.HTTP_401_UNAUTHORIZED,

            detail="Invalid Email"

        )

    valid = utils.verify_password(

        user_credentials.password,

        user.password

    )

    if not valid:

        raise HTTPException(

            status_code=status.HTTP_401_UNAUTHORIZED,

            detail="Invalid Password"

        )

    access_token = oauth2.create_access_token(

        data={

            "user_id": user.user_id,

            "role": user.role

        }

    )

    return {

        "access_token": access_token,

        "token_type": "bearer"

    }