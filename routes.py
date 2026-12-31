from fastapi import APIRouter, HTTPException
from botocore.exceptions import ClientError
from uuid import uuid4

from database import employee_table
from models import EmployeeCreate, EmployeeUpdate

router = APIRouter(prefix="/employees", tags=["Employees"])


# CREATE EMPLOYEE
@router.post("/", status_code=201)
def create_employee(employee: EmployeeCreate):
    empid = str(uuid4())

    employee_data = {
        "empid": empid,
        **employee.model_dump()
    }

    try:
        employee_table.put_item(Item=employee_data)

        return {
            "message": "Employee has been created successfully",
            "employee": employee_data
        }

    except ClientError:
        raise HTTPException(
            status_code=500,
            detail="Unable to create employee"
        )


# GET ALL EMPLOYEES
@router.get("/")
def get_all_employees():
    try:
        response = employee_table.scan()
        employees = response.get("Items", [])

        while "LastEvaluatedKey" in response:
            response = employee_table.scan(
                ExclusiveStartKey=response["LastEvaluatedKey"]
            )
            employees.extend(response.get("Items", []))

        return {
            "total_employees": len(employees),
            "employees": employees
        }

    except ClientError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve employees"
        )


# GET EMPLOYEE BY ID
@router.get("/{empid}")
def get_employee(empid: str):
    try:
        response = employee_table.get_item(
            Key={"empid": empid}
        )

        employee = response.get("Item")

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return employee

    except ClientError:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve employee"
        )


# UPDATE EMPLOYEE
@router.put("/{empid}")
def update_employee(empid: str, employee: EmployeeUpdate):
    try:
        response = employee_table.update_item(
            Key={"empid": empid},
            UpdateExpression=(
                "SET first_name = :first, "
                "last_name = :last, "
                "email = :email, "
                "department = :department, "
                "salary = :salary"
            ),
            ExpressionAttributeValues={
                ":first": employee.first_name,
                ":last": employee.last_name,
                ":email": employee.email,
                ":department": employee.department,
                ":salary": employee.salary
            },
            ConditionExpression="attribute_exists(empid)",
            ReturnValues="ALL_NEW"
        )

        return {
            "message": "Employee updated successfully",
            "employee": response["Attributes"]
        }

    except ClientError as error:
        if error.response["Error"]["Code"] == "ConditionalCheckFailedException":
            raise HTTPException(status_code=404, detail="Employee not found")

        raise HTTPException(status_code=500, detail="Unable to update employee")


# DELETE EMPLOYEE
@router.delete("/{empid}")
def delete_employee(empid: str):
    try:
        employee_table.delete_item(
            Key={"empid": empid},
            ConditionExpression="attribute_exists(empid)"
        )

        return {
            "message": "Employee deleted successfully",
            "empid": empid
        }

    except ClientError as error:
        if error.response["Error"]["Code"] == "ConditionalCheckFailedException":
            raise HTTPException(status_code=404, detail="Employee not found")

        raise HTTPException(status_code=500, detail="Unable to delete employee")