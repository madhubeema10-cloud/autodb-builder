def generate_schema(text):
    text = text.lower()

    if "student" in text:
        return """
Tables:
1. Students(id, name, email)
2. Courses(id, course_name)

SQL:
CREATE TABLE Students (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  email VARCHAR(100)
);

CREATE TABLE Courses (
  id INT PRIMARY KEY,
  course_name VARCHAR(100)
);
"""

    elif "hospital" in text:
        return """
Tables:
1. Patients(id, name, age)
2. Doctors(id, name, specialization)

SQL:
CREATE TABLE Patients (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  age INT
);

CREATE TABLE Doctors (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  specialization VARCHAR(100)
);
"""

    elif "bank" in text:
        return """
Tables:
1. Customers(id, name, balance)
2. Transactions(id, customer_id, amount)

SQL:
CREATE TABLE Customers (
  id INT PRIMARY KEY,
  name VARCHAR(100),
  balance INT
);

CREATE TABLE Transactions (
  id INT PRIMARY KEY,
  customer_id INT,
  amount INT,
  FOREIGN KEY (customer_id) REFERENCES Customers(id)
);
"""

    else:
        return """
Tables:
Try using keywords like student, hospital, bank

SQL:
-- No schema generated
"""