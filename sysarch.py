from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import date
import uuid

app = FastAPI(title="Employee Management System")

class EmployeeCreate(BaseModel):
    name: str
    department: str
    email: str
    hire_date: date
    salary: float

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    email: Optional[str] = None
    hire_date: Optional[date] = None
    salary: Optional[float] = None

employees: dict[str, dict] = {
    "1": {
        "name": "Joshua",
        "department": "Engineering",
        "email": "joshua@example.com",
        "hire_date": str(date.today()),
        "salary": 150.0,
    },
    "2": {
        "name": "Jane",
        "department": "Marketing",
        "email": "jane@example.com",
        "hire_date": str(date.today()),
        "salary": 230.0,
    },
}

@app.get("/")
def root():
    return {"message": "Welcome to the Employee Management System"}


@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee(employee_id: str):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employees[employee_id]

@app.post("/employees")
def create_employee(employee: EmployeeCreate):
    employee_id = str(uuid.uuid4())
    employees[employee_id] = employee.model_dump()
    return employees[employee_id]


@app.put("/employees/{employee_id}")
def update_employee(employee_id: str, employee: EmployeeUpdate):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    employees[employee_id].update(employee.model_dump(exclude_unset=True))
    return employees[employee_id]

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: str):
    if employee_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")
    del employees[employee_id]
    return {"message": "Employee deleted"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("sysarch:app", host="0.0.0.0", port=8000)
