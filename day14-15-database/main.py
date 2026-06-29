from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import db

app = FastAPI()

class Employee(BaseModel):
    id: str
    name: str
    department: str
    salary: float

@app.post("/employees")
def add_employee(emp: Employee):
    conn = db.get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?)", 
                       (emp.id, emp.name, emp.department, emp.salary))
        conn.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    finally:
        conn.close()
    return {"message": "Employee added successfully"}

@app.get("/employees")
def get_all_employees():
    conn = db.get_db_connection()
    employees = conn.execute("SELECT * FROM employees").fetchall()
    conn.close()
    return [dict(row) for row in employees]

@app.get("/employees/{id}")
def get_employee(id: str):
    conn = db.get_db_connection()
    emp = conn.execute("SELECT * FROM employees WHERE employee_id = ?", (id,)).fetchone()
    conn.close()
    if emp is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return dict(emp)

@app.put("/employees/{id}")
def update_employee(id: str, emp: Employee):
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE employees SET name=?, department=?, salary=? WHERE employee_id=?", 
                   (emp.name, emp.department, emp.salary, id))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Employee not found")
    conn.commit()
    conn.close()
    return {"message": "Employee updated successfully"}

@app.delete("/employees/{id}")
def delete_employee(id: str):
    conn = db.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE employee_id=?", (id,))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Employee not found")
    conn.commit()
    conn.close()
    return {"message": "Employee deleted successfully"}