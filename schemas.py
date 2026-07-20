from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    user_id: int
    username: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True


class EmployeeCreate(BaseModel):
    user_id: int
    employee_code: str
    full_name: str
    gender: str
    phone: str
    department: str
    designation: str
    joining_date: date
    salary: float
    manager_id: Optional[int] = None


class EmployeeUpdate(BaseModel):
    employee_code: Optional[str] = None
    full_name: Optional[str] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    joining_date: Optional[date] = None
    salary: Optional[float] = None
    manager_id: Optional[int] = None


class EmployeeResponse(BaseModel):
    employee_id: int
    user_id: int
    employee_code: str
    full_name: str
    gender: str
    phone: str
    department: str
    designation: str
    joining_date: date
    salary: float
    manager_id: Optional[int]

    class Config:
        from_attributes = True


class LeaveTypeCreate(BaseModel):
    leave_name: str
    total_days: int
    description: Optional[str] = None


class LeaveTypeUpdate(BaseModel):
    leave_name: Optional[str] = None
    total_days: Optional[int] = None
    description: Optional[str] = None


class LeaveTypeResponse(BaseModel):
    leave_type_id: int
    leave_name: str
    total_days: int
    description: Optional[str]

    class Config:
        from_attributes = True


class LeaveBalanceCreate(BaseModel):
    employee_id: int
    leave_type_id: int
    total_leave: int
    used_leave: int
    remaining_leave: int


class LeaveBalanceResponse(BaseModel):
    balance_id: int
    employee_id: int
    leave_type_id: int
    total_leave: int
    used_leave: int
    remaining_leave: int

    class Config:
        from_attributes = True

class LeaveRequestCreate(BaseModel):
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    total_days: int
    reason: str


class LeaveRequestUpdate(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    total_days: Optional[int] = None
    reason: Optional[str] = None
    status: Optional[str] = None


class LeaveRequestResponse(BaseModel):
    request_id: int
    employee_id: int
    leave_type_id: int
    start_date: date
    end_date: date
    total_days: int
    reason: str
    status: str
    applied_date: datetime

    class Config:
        from_attributes = True

class LeaveApprovalCreate(BaseModel):
    request_id: int
    manager_id: int
    action: str
    remarks: str


class LeaveApprovalResponse(BaseModel):
    approval_id: int
    request_id: int
    manager_id: int
    action: str
    remarks: str
    action_date: datetime

    class Config:
        from_attributes = True