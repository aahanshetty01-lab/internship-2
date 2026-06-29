-- Create tables
CREATE TABLE departments (
    department_id INTEGER PRIMARY KEY AUTOINCREMENT,
    department_name TEXT
);

CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    department TEXT,
    email TEXT
);

-- Insert records (at least 3 employees, 3 departments)
INSERT INTO departments (department_name) VALUES 
('HR'), 
('Finance'), 
('Engineering');

INSERT INTO employees (name, department, email) VALUES
('John Doe', 'HR', 'john@company.com'),
('Jane Smith', 'Finance', 'jane@company.com'),
('Alice Jones', 'Engineering', 'alice@company.com');

-- Select all employees
SELECT * FROM employees;

-- Select employee by ID
SELECT * FROM employees WHERE employee_id = 1;

-- Update employee department
UPDATE employees SET department = 'Finance' WHERE employee_id = 1;

-- Delete employee by ID
DELETE FROM employees WHERE employee_id = 3;