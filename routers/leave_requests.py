from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/leave-requests",
    tags=["Leave Requests"]
)

@router.post(
    "/",
    response_model=schemas.LeaveRequestResponse
)
def apply_leave(
    leave_request: schemas.LeaveRequestCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.create_leave_request(
        db,
        leave_request
    )


@router.get(
    "/",
    response_model=List[schemas.LeaveRequestResponse]
)
def get_all_leave_requests(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.get_all_leave_requests(db)


@router.get(
    "/{request_id}",
    response_model=schemas.LeaveRequestResponse
)
def get_leave_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave = crud.get_leave_request(
        db,
        request_id
    )

    if leave is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Request Not Found"
        )

    return leave


@router.put(
    "/{request_id}",
    response_model=schemas.LeaveRequestResponse
)
def update_leave_request(
    request_id: int,
    leave_request: schemas.LeaveRequestUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    updated_leave = crud.update_leave_request(
        db,
        request_id,
        leave_request
    )

    if updated_leave is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Request Not Found"
        )

    return updated_leave

@router.put("/cancel/{request_id}")
def cancel_leave_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave = crud.cancel_leave_request(
        db,
        request_id
    )

    if leave is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Request Not Found"
        )

    return {
        "message": "Leave Request Cancelled Successfully"
    }


@router.delete("/{request_id}")
def delete_leave_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave = crud.delete_leave_request(
        db,
        request_id
    )

    if leave is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Request Not Found"
        )

    return {
        "message": "Leave Request Deleted Successfully"
    }