from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import Enum
from sqlalchemy import Text
from sqlalchemy import Boolean
from sqlalchemy import DECIMAL
from sqlalchemy import TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from database import Base
class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(Enum("Admin", "Manager", "Employee"), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(TIMESTAMP, server_default=func.now())

    employee = relationship("Employee", back_populates="user")


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), unique=True)

    employee_code = Column(String(20), unique=True)
    full_name = Column(String(150), nullable=False)
    gender = Column(Enum("Male", "Female", "Other"))
    phone = Column(String(15))
    department = Column(String(100))
    designation = Column(String(100))
    joining_date = Column(Date)
    salary = Column(DECIMAL(10, 2))

    manager_id = Column(Integer, ForeignKey("employees.employee_id"))

    user = relationship("User", back_populates="employee")

    leave_balances = relationship(
        "LeaveBalance",
        back_populates="employee"
    )

    leave_requests = relationship(
        "LeaveRequest",
        back_populates="employee"
    )

    approvals = relationship(
        "LeaveApproval",
        back_populates="manager"
    )


class LeaveType(Base):
    __tablename__ = "leave_types"

    leave_type_id = Column(Integer, primary_key=True, index=True)
    leave_name = Column(String(100), nullable=False)
    total_days = Column(Integer, nullable=False)
    description = Column(String(255))

    leave_balances = relationship(
        "LeaveBalance",
        back_populates="leave_type"
    )

    leave_requests = relationship(
        "LeaveRequest",
        back_populates="leave_type"
    )


class LeaveBalance(Base):
    __tablename__ = "leave_balance"

    balance_id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.employee_id")
    )

    leave_type_id = Column(
        Integer,
        ForeignKey("leave_types.leave_type_id")
    )

    total_leave = Column(Integer)
    used_leave = Column(Integer, default=0)
    remaining_leave = Column(Integer)

    employee = relationship(
        "Employee",
        back_populates="leave_balances"
    )

    leave_type = relationship(
        "LeaveType",
        back_populates="leave_balances"
    )


class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    request_id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.employee_id")
    )

    leave_type_id = Column(
        Integer,
        ForeignKey("leave_types.leave_type_id")
    )

    start_date = Column(Date)
    end_date = Column(Date)
    total_days = Column(Integer)

    reason = Column(Text)

    status = Column(
        Enum(
            "Pending",
            "Approved",
            "Rejected",
            "Cancelled"
        ),
        default="Pending"
    )

    applied_date = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    employee = relationship(
        "Employee",
        back_populates="leave_requests"
    )

    leave_type = relationship(
        "LeaveType",
        back_populates="leave_requests"
    )

    approvals = relationship(
        "LeaveApproval",
        back_populates="leave_request"
    )


class LeaveApproval(Base):
    __tablename__ = "leave_approvals"

    approval_id = Column(Integer, primary_key=True, index=True)

    request_id = Column(
        Integer,
        ForeignKey("leave_requests.request_id")
    )

    manager_id = Column(
        Integer,
        ForeignKey("employees.employee_id")
    )

    action = Column(
        Enum(
            "Approved",
            "Rejected"
        )
    )

    remarks = Column(String(255))

    action_date = Column(
        TIMESTAMP,
        server_default=func.now()
    )

    leave_request = relationship(
        "LeaveRequest",
        back_populates="approvals"
    )

    manager = relationship(
        "Employee",
        back_populates="approvals"
    )