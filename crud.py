from sqlalchemy.orm import Session

import models
import schemas
import utils
def create_user(db: Session, user: schemas.UserCreate):

    hashed_password = utils.hash_password(user.password)

    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hashed_password,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def get_all_users(db: Session):

    return db.query(models.User).all()

def get_user(db: Session, user_id: int):

    return db.query(models.User).filter(
        models.User.user_id == user_id
    ).first()

def get_user_by_email(db: Session, email: str):

    return db.query(models.User).filter(
        models.User.email == email
    ).first()

def update_user(db: Session, user_id: int, user: schemas.UserCreate):

    db_user = db.query(models.User).filter(
        models.User.user_id == user_id
    ).first()

    if db_user:

        db_user.username = user.username
        db_user.email = user.email
        db_user.password = utils.hash_password(user.password)
        db_user.role = user.role

        db.commit()
        db.refresh(db_user)

    return db_user

def delete_user(db: Session, user_id: int):

    db_user = db.query(models.User).filter(
        models.User.user_id == user_id
    ).first()

    if db_user:

        db.delete(db_user)
        db.commit()

    return db_user

def create_employee(db: Session, employee: schemas.EmployeeCreate):

    new_employee = models.Employee(
        user_id=employee.user_id,
        employee_code=employee.employee_code,
        full_name=employee.full_name,
        gender=employee.gender,
        phone=employee.phone,
        department=employee.department,
        designation=employee.designation,
        joining_date=employee.joining_date,
        salary=employee.salary,
        manager_id=employee.manager_id
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee

def get_all_employees(db: Session):

    return db.query(models.Employee).all()


def get_employee(db: Session, employee_id: int):

    return db.query(models.Employee).filter(
        models.Employee.employee_id == employee_id
    ).first()


def update_employee(
    db: Session,
    employee_id: int,
    employee: schemas.EmployeeUpdate
):

    db_employee = db.query(models.Employee).filter(
        models.Employee.employee_id == employee_id
    ).first()

    if db_employee:

        db_employee.employee_code = employee.employee_code
        db_employee.full_name = employee.full_name
        db_employee.gender = employee.gender
        db_employee.phone = employee.phone
        db_employee.department = employee.department
        db_employee.designation = employee.designation
        db_employee.joining_date = employee.joining_date
        db_employee.salary = employee.salary
        db_employee.manager_id = employee.manager_id

        db.commit()
        db.refresh(db_employee)

    return db_employee

def delete_employee(
    db: Session,
    employee_id: int
):

    db_employee = db.query(models.Employee).filter(
        models.Employee.employee_id == employee_id
    ).first()

    if db_employee:

        db.delete(db_employee)
        db.commit()

    return db_employee
def search_employee(
    db: Session,
    name: str
):

    return db.query(models.Employee).filter(
        models.Employee.full_name.ilike(f"%{name}%")
    ).all()
    
def create_leave_type(
    db: Session,
    leave_type: schemas.LeaveTypeCreate
):

    new_leave_type = models.LeaveType(
        leave_name=leave_type.leave_name,
        total_days=leave_type.total_days,
        description=leave_type.description
    )

    db.add(new_leave_type)
    db.commit()
    db.refresh(new_leave_type)

    return new_leave_type

def get_all_leave_types(db: Session):

    return db.query(
        models.LeaveType
    ).all()

def get_leave_type(
    db: Session,
    leave_type_id: int
):

    return db.query(
        models.LeaveType
    ).filter(
        models.LeaveType.leave_type_id == leave_type_id
    ).first()


def update_leave_type(
    db: Session,
    leave_type_id: int,
    leave_type: schemas.LeaveTypeUpdate
):

    db_leave_type = db.query(
        models.LeaveType
    ).filter(
        models.LeaveType.leave_type_id == leave_type_id
    ).first()

    if db_leave_type:

        db_leave_type.leave_name = leave_type.leave_name
        db_leave_type.total_days = leave_type.total_days
        db_leave_type.description = leave_type.description

        db.commit()
        db.refresh(db_leave_type)

    return db_leave_type

def delete_leave_type(
    db: Session,
    leave_type_id: int
):

    db_leave_type = db.query(
        models.LeaveType
    ).filter(
        models.LeaveType.leave_type_id == leave_type_id
    ).first()

    if db_leave_type:

        db.delete(db_leave_type)
        db.commit()

    return db_leave_type

def create_leave_request(
    db: Session,
    leave_request: schemas.LeaveRequestCreate
):

    new_leave = models.LeaveRequest(
        employee_id=leave_request.employee_id,
        leave_type_id=leave_request.leave_type_id,
        start_date=leave_request.start_date,
        end_date=leave_request.end_date,
        total_days=leave_request.total_days,
        reason=leave_request.reason,
        status="Pending"
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave


def get_all_leave_requests(db: Session):

    return db.query(
        models.LeaveRequest
    ).all()


def get_leave_request(
    db: Session,
    request_id: int
):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.request_id == request_id
    ).first()


def update_leave_request(
    db: Session,
    request_id: int,
    leave_request: schemas.LeaveRequestUpdate
):

    db_leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.request_id == request_id
    ).first()

    if db_leave:

        if leave_request.start_date is not None:
            db_leave.start_date = leave_request.start_date

        if leave_request.end_date is not None:
            db_leave.end_date = leave_request.end_date

        if leave_request.total_days is not None:
            db_leave.total_days = leave_request.total_days

        if leave_request.reason is not None:
            db_leave.reason = leave_request.reason

        if leave_request.status is not None:
            db_leave.status = leave_request.status

        db.commit()
        db.refresh(db_leave)

    return db_leave

def cancel_leave_request(
    db: Session,
    request_id: int
):

    db_leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.request_id == request_id
    ).first()

    if db_leave:

        db_leave.status = "Cancelled"

        db.commit()
        db.refresh(db_leave)

    return db_leave

def delete_leave_request(
    db: Session,
    request_id: int
):

    db_leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.request_id == request_id
    ).first()

    if db_leave:

        db.delete(db_leave)
        db.commit()

    return db_leave


def create_leave_balance(
    db: Session,
    leave_balance: schemas.LeaveBalanceCreate
):

    new_balance = models.LeaveBalance(
        employee_id=leave_balance.employee_id,
        leave_type_id=leave_balance.leave_type_id,
        total_leave=leave_balance.total_leave,
        used_leave=leave_balance.used_leave,
        remaining_leave=leave_balance.remaining_leave
    )

    db.add(new_balance)
    db.commit()
    db.refresh(new_balance)

    return new_balance


def get_all_leave_balances(db: Session):

    return db.query(
        models.LeaveBalance
    ).all()


def get_leave_balance(
    db: Session,
    employee_id: int
):

    return db.query(
        models.LeaveBalance
    ).filter(
        models.LeaveBalance.employee_id == employee_id
    ).all()


def update_leave_balance(
    db: Session,
    balance_id: int,
    leave_balance: schemas.LeaveBalanceCreate
):

    db_balance = db.query(
        models.LeaveBalance
    ).filter(
        models.LeaveBalance.balance_id == balance_id
    ).first()

    if db_balance:

        db_balance.total_leave = leave_balance.total_leave
        db_balance.used_leave = leave_balance.used_leave
        db_balance.remaining_leave = leave_balance.remaining_leave

        db.commit()
        db.refresh(db_balance)

    return db_balance

def delete_leave_balance(
    db: Session,
    balance_id: int
):

    db_balance = db.query(
        models.LeaveBalance
    ).filter(
        models.LeaveBalance.balance_id == balance_id
    ).first()

    if db_balance:

        db.delete(db_balance)
        db.commit()

    return db_balance

def approve_leave(
    db: Session,
    approval: schemas.LeaveApprovalCreate
):

    leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.request_id == approval.request_id
    ).first()

    if leave:

        leave.status = approval.action

    new_approval = models.LeaveApproval(
        request_id=approval.request_id,
        manager_id=approval.manager_id,
        action=approval.action,
        remarks=approval.remarks
    )

    db.add(new_approval)
    db.commit()
    db.refresh(new_approval)

    return new_approval

def get_all_approvals(db: Session):

    return db.query(
        models.LeaveApproval
    ).all()

def employee_leave_report(db: Session):

    results = db.query(
        models.Employee,
        models.LeaveRequest,
        models.LeaveType
    ).join(
        models.LeaveRequest,
        models.Employee.employee_id == models.LeaveRequest.employee_id
    ).join(
        models.LeaveType,
        models.LeaveRequest.leave_type_id == models.LeaveType.leave_type_id
    ).all()

    report = []

    for emp, leave, leave_type in results:
        report.append({
            "employee_id": emp.employee_id,
            "employee_name": emp.full_name,
            "department": emp.department,
            "leave_name": leave_type.leave_name,
            "start_date": leave.start_date,
            "end_date": leave.end_date,
            "total_days": leave.total_days,
            "status": leave.status
        })

    return report

def leave_balance_report(db: Session):

    results = db.query(
        models.Employee,
        models.LeaveBalance,
        models.LeaveType
    ).join(
        models.LeaveBalance,
        models.Employee.employee_id == models.LeaveBalance.employee_id
    ).join(
        models.LeaveType,
        models.LeaveBalance.leave_type_id == models.LeaveType.leave_type_id
    ).all()

    report = []

    for emp, balance, leave_type in results:
        report.append({
            "employee_id": emp.employee_id,
            "employee_name": emp.full_name,
            "department": emp.department,
            "leave_name": leave_type.leave_name,
            "total_leave": balance.total_leave,
            "used_leave": balance.used_leave,
            "remaining_leave": balance.remaining_leave
        })

    return report