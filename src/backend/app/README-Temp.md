# FastAPI Employee Scheduling API
This project is a simple API built using FastAPI that allows you to interact with a Firebase Firestore database. The API provides endpoints to fetch employees from Firestore and to add new employees to the database.

# Features
Get all employees: Fetches all employees from the Firestore database.
Add a new employee: Adds a new employee to the Firestore database.

# Requirements
Python 3.7+
Firebase Admin SDK credentials (private key JSON file)
FastAPI
Uvicorn

# Installation
## 1. Clone the Repository
bash
Copy code
git clone <repository-url>
cd <repository-folder>
## 2. Set Up Firebase Admin SDK
You need to set up Firebase for your project. Follow these steps:

Go to the Firebase Console.
Select your project.
Go to Project Settings > Service accounts.
Generate a new private key and download the JSON file.
Place the JSON file in the project directory (e.g., scheduling-system-db-firebase-adminsdk.json).
## 3. Create a Virtual Environment (Optional)
It's recommended to use a virtual environment for the project. To create one:

bash
Copy code
python -m venv venv
source venv/bin/activate  # On Windows, use: venv\Scripts\activate
## 4. Install Dependencies
Use pip to install the required dependencies:

bash
Copy code
pip install -r requirements.txt
If there is no requirements.txt file, create one with the following contents:

Copy code
fastapi
uvicorn
firebase-admin
pydantic
You can also install them manually:

bash
Copy code
pip install fastapi uvicorn firebase-admin
## 5. Update Firebase Credentials
Make sure your Firebase Admin SDK JSON file is correctly referenced in the code. Replace the path in main.py:

python
Copy code
cred = credentials.Certificate(r'path/to/your/firebase-adminsdk.json')
Replace 'path/to/your/firebase-adminsdk.json' with the correct path to your downloaded Firebase Admin SDK JSON file.

Running the API
Once everything is set up, you can run the FastAPI application using Uvicorn.

bash
Copy code
uvicorn main:app --reload
This will start the FastAPI server at http://127.0.0.1:8000.

#API Endpoints
## 1. Get All Employees
Endpoint: /employees
Method: GET
Description: Fetch all employees from the Firestore database.
Example Request:

bash
Copy code
curl -X GET "http://127.0.0.1:8000/employees"
Example Response:

json
Copy code
{
  "employees": [
    {
      "employee_id": "E1",
      "employee_name": "John Doe",
      "employee_contact": "+123456789",
      "employee_availability": "[[1, 0, 1], [0, 0, 0]]",
      "employee_phone": "+123456789",
      "employee_role": "Manager"
    }
  ]
}
## 2. Add a New Employee
Endpoint: /employees
Method: POST
Description: Add a new employee to the Firestore database.
Example Request:

bash
Copy code
curl -X POST "http://127.0.0.1:8000/employees" -H "Content-Type: application/json" -d '{
    "employee_id": "E1",
    "id": "1",
    "name": "Redhwan",
    "contact": "+46766952141",
    "availability": "[[1, 0, 1], [0, 0, 0], [0, 0, 1], [0, 0, 1], [0, 1, 1], [0, 1, 1], [1, 0, 0]]",
    "phone": "+46766952141",
    "role": "manager"
}'
Example Response:

json
Copy code
{
  "message": "Employee Redhwan added successfully"
}
Folder Structure
graphql
Copy code

# project-directory/
├── main.py                         
├── scheduling-system-db-firebase-adminsdk.json  
             
