from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/leave-types",
    tags=["Leave Types"]
)


# ==========================================
# CREATE LEAVE TYPE
# ==========================================

@router.post(
    "/",
    response_model=schemas.LeaveTypeResponse
)
def create_leave_type(
    leave_type: schemas.LeaveTypeCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.create_leave_type(
        db,
        leave_type
    )


# ==========================================
# GET ALL LEAVE TYPES
# ==========================================

@router.get(
    "/",
    response_model=List[schemas.LeaveTypeResponse]
)
def get_all_leave_types(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.get_all_leave_types(db)


# ==========================================
# GET LEAVE TYPE BY ID
# ==========================================

@router.get(
    "/{leave_type_id}",
    response_model=schemas.LeaveTypeResponse
)
def get_leave_type(
    leave_type_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave_type = crud.get_leave_type(
        db,
        leave_type_id
    )

    if leave_type is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Type Not Found"
        )

    return leave_type


# ==========================================
# UPDATE LEAVE TYPE
# ==========================================

@router.put(
    "/{leave_type_id}",
    response_model=schemas.LeaveTypeResponse
)
def update_leave_type(
    leave_type_id: int,
    leave_type: schemas.LeaveTypeUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    updated_leave_type = crud.update_leave_type(
        db,
        leave_type_id,
        leave_type
    )

    if updated_leave_type is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Type Not Found"
        )

    return updated_leave_type


# ==========================================
# DELETE LEAVE TYPE
# ==========================================

@router.delete("/{leave_type_id}")
def delete_leave_type(
    leave_type_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave_type = crud.delete_leave_type(
        db,
        leave_type_id
    )

    if leave_type is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Type Not Found"
        )

    return {
        "message": "Leave Type Deleted Successfully"
    }