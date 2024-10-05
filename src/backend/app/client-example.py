import requests
import json

API_URL = "http://127.0.0.1:8000"  # Update with your FastAPI server URL if different

# Function to get all employees from the API
def get_employees():
    url = f"{API_URL}/employees"
    response = requests.get(url)
    
    if response.status_code == 200:
        employees = response.json().get("employees", [])
        print("Employees fetched successfully:")
        for employee in employees:
            print(json.dumps(employee, indent=4))
    else:
        print(f"Failed to fetch employees. Status Code: {response.status_code}")

# Function to add a new employee to the API
def add_employee(employee_id, id, name, contact, availability, phone, role):
    url = f"{API_URL}/employees"
    payload = {
        "employee_id": employee_id,
        "id": id,
        "name": name,
        "contact": contact,
        "availability": availability,
        "phone": phone,
        "role": role
    }
    headers = {
        'Content-Type': 'application/json'
    }

    response = requests.post(url, data=json.dumps(payload), headers=headers)
    
    if response.status_code == 200:
        print(f"Employee {name} added successfully.")
    else:
        print(f"Failed to add employee. Status Code: {response.status_code}")

# Example usage
if __name__ == "__main__":
    # Get all employees
    get_employees()

    # Add a new employee
    add_employee(
        employee_id="E1",
        id="1",
        name="Redhwan",
        contact="+46766952141",
        availability="[[1, 0, 1], [0, 0, 0], [0, 0, 1], [0, 0, 1], [0, 1, 1], [0, 1, 1], [1, 0, 0]]",
        phone="+46766952141",
        role="manager"
    )

    # Fetch employees again to see the new addition
    get_employees()