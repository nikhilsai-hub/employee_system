from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud
import schemas
import models
import oauth2

from database import get_db

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# ==========================================
# CREATE EMPLOYEE
# ==========================================

@router.post(
    "/",
    response_model=schemas.EmployeeResponse
)
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.create_employee(
        db,
        employee
    )


# ==========================================
# GET ALL EMPLOYEES
# ==========================================

@router.get(
    "/",
    response_model=List[schemas.EmployeeResponse]
)
def get_all_employees(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.get_all_employees(db)


# ==========================================
# GET EMPLOYEE BY ID
# ==========================================

@router.get(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    employee = crud.get_employee(
        db,
        employee_id
    )

    if employee is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee Not Found"
        )

    return employee


# ==========================================
# UPDATE EMPLOYEE
# ==========================================

@router.put(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee: schemas.EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    updated_employee = crud.update_employee(
        db,
        employee_id,
        employee
    )

    if updated_employee is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee Not Found"
        )

    return updated_employee


# ==========================================
# DELETE EMPLOYEE
# ==========================================

@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    employee = crud.delete_employee(
        db,
        employee_id
    )

    if employee is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee Not Found"
        )

    return {
        "message": "Employee Deleted Successfully"
    }


# ==========================================
# SEARCH EMPLOYEE
# ==========================================

@router.get("/search/{name}")
def search_employee(
    name: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):

    return crud.search_employee(
        db,
        name
    )