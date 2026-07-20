from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/approvals",
    tags=["Leave Approvals"]
)


@router.post(
    "/",
    response_model=schemas.LeaveApprovalResponse
)
def approve_leave(
    approval: schemas.LeaveApprovalCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    leave_request = crud.get_leave_request(
        db,
        approval.request_id
    )

    if leave_request is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Leave Request Not Found"
        )

    return crud.approve_leave(
        db,
        approval
    )


@router.get(
    "/",
    response_model=List[schemas.LeaveApprovalResponse]
)
def get_all_approvals(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.get_all_approvals(db)

@router.get(
    "/{request_id}",
    response_model=List[schemas.LeaveApprovalResponse]
)
def get_approval_by_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    approvals = db.query(
        models.LeaveApproval
    ).filter(
        models.LeaveApproval.request_id == request_id
    ).all()

    if not approvals:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Approval Record Not Found"
        )

    return approvals

@router.delete("/{approval_id}")
def delete_approval(
    approval_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    approval = db.query(
        models.LeaveApproval
    ).filter(
        models.LeaveApproval.approval_id == approval_id
    ).first()

    if approval is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Approval Record Not Found"
        )

    db.delete(approval)
    db.commit()

    return {
        "message": "Approval Deleted Successfully"
    }