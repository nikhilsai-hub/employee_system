from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/leave-balance",
    tags=["Leave Balance"]
)


# ==========================================
# CREATE LEAVE BALANCE
# ==========================================

@router.post(
    "/",
    response_model=schemas.LeaveBalanceResponse
)
def create_leave_balance(
    leave_balance: schemas.LeaveBalanceCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.create_leave_balance(
        db,
        leave_balance
    )


# ==========================================
# GET ALL LEAVE BALANCES
# ==========================================

@router.get(
    "/",
    response_model=List[schemas.LeaveBalanceResponse]
)
def get_all_leave_balances(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.get_all_leave_balances(db)


# ==========================================
# GET EMPLOYEE LEAVE BALANCE
# ==========================================

@router.get(
    "/{employee_id}",
    response_model=List[schemas.LeaveBalanceResponse]
)
def get_leave_balance(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    balances = crud.get_leave_balance(
        db,
        employee_id
    )

    if not balances:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Balance Not Found"
        )

    return balances


# ==========================================
# UPDATE LEAVE BALANCE
# ==========================================

@router.put(
    "/{balance_id}",
    response_model=schemas.LeaveBalanceResponse
)
def update_leave_balance(
    balance_id: int,
    leave_balance: schemas.LeaveBalanceCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    updated_balance = crud.update_leave_balance(
        db,
        balance_id,
        leave_balance
    )

    if updated_balance is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Balance Not Found"
        )

    return updated_balance


# ==========================================
# DELETE LEAVE BALANCE
# ==========================================

@router.delete("/{balance_id}")
def delete_leave_balance(
    balance_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    balance = crud.delete_leave_balance(
        db,
        balance_id
    )

    if balance is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Balance Not Found"
        )

    return {
        "message": "Leave Balance Deleted Successfully"
    }