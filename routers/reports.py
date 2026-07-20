from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# ==========================================
# EMPLOYEE LEAVE REPORT
# ==========================================

@router.get("/employee-leave-report")
def employee_leave_report(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.employee_leave_report(db)


# ==========================================
# LEAVE BALANCE REPORT
# ==========================================

@router.get("/leave-balance-report")
def leave_balance_report(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.leave_balance_report(db)


# ==========================================
# PENDING LEAVE REQUESTS
# ==========================================

@router.get("/pending-leaves")
def pending_leaves(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.status == "Pending"
    ).all()


# ==========================================
# APPROVED LEAVE REQUESTS
# ==========================================

@router.get("/approved-leaves")
def approved_leaves(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.status == "Approved"
    ).all()


# ==========================================
# REJECTED LEAVE REQUESTS
# ==========================================

@router.get("/rejected-leaves")
def rejected_leaves(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.status == "Rejected"
    ).all()


# ==========================================
# CANCELLED LEAVE REQUESTS
# ==========================================

@router.get("/cancelled-leaves")
def cancelled_leaves(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.status == "Cancelled"
    ).all()