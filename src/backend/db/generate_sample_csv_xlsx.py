



import pandas as pd
import random
from datetime import datetime, timedelta

def generate_sample_data(num_employees=50):
    employees = []
    roles = ["Cashier", "Manager", "Sales Associate", "Stock Clerk", "Customer Service"]
    
    for i in range(num_employees):
        employee = {
            "id": f"EMP{i+1:03d}",
            "name": f"Employee {i+1}",
            "contact": f"employee{i+1}@example.com",
            "phone": f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
            "role": random.choice(roles),
            "employer_id": "EMP001",  # Assuming all employees belong to the same employer
        }
        employees.append(employee)
    
    return employees

def generate_csv(filename="sample_employees.csv"):
    data = generate_sample_data()
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Generated {filename}")

def generate_xlsx(filename="sample_employees.xlsx"):
    data = generate_sample_data()
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Generated {filename}")

if __name__ == "__main__":
    generate_csv()
    generate_xlsx()
