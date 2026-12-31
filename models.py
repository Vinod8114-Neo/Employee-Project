from decimal import Decimal
from pydantic import BaseModel, Field


class EmployeeCreate(BaseModel):
    first_name: str = Field(min_length=2)
    last_name: str = Field(min_length=2)
    email: str
    department: str
    salary: Decimal = Field(gt=0)


class EmployeeUpdate(EmployeeCreate):
    pass