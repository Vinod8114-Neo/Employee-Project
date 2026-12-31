import os
import boto3
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
TABLE_NAME = os.getenv("DYNAMODB_TABLE", "Employee_Details")

dynamodb = boto3.resource(
    "dynamodb",
    region_name=AWS_REGION
)

employee_table = dynamodb.Table(TABLE_NAME)


def test_connection():
    try:
        employee_table.load()

        print("DynamoDB connection successful!")
        print("Table Name:", employee_table.table_name)
        print("Table Status:", employee_table.table_status)

    except Exception as error:
        print("DynamoDB connection failed, try again!")
        print("Error:", error)


if __name__ == "__main__":
    test_connection()