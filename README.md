## Freelancer Time Tracking System

Project Description

The Freelancer Time Tracking System is a Python-based command-line application designed to help freelancers organize their projects and monitor their working hours.

Users can create projects, add client information, define hourly rates, record working hours, calculate billable amounts, and export time records into CSV format.

Features

* Create and manage freelancer projects.
* Store client information.
* Set hourly rates.
* Record daily working hours.
* Search projects by name or client.
* Update project status.
* View individual project reports.
* Calculate total working hours.
* Calculate total billable amounts.
* Export time entries into CSV.

Technologies Used

* Python
* JSON
* CSV
* File Handling
* Object-Oriented Programming
* Python DateTime

Project Structure

Freelancer_Time_Tracker/
│
├── main.py
├── tracker.py
├── storage.py
├── validators.py
├── data/
│   ├── .gitkeep
│   └── tracker.json
├── exports/
│   └── .gitkeep
├── requirements.txt
├── .gitignore
└── README.md

Installation

Step 1: Clone the repository.

git clone https://github.com/YOUR_USERNAME/Freelancer_Time_Tracker.git

Step 2: Open the project directory.

cd Freelancer_Time_Tracker

Step 3: Create a virtual environment (optional).

python -m venv venv

Step 4: Activate the virtual environment.

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

Step 5: Run the application.

python main.py

No external Python packages are required.

Application Workflow

1. Add a new project.
2. Enter the client name and hourly rate.
3. Record the hours spent working on the project.
4. View all recorded time entries.
5. Generate a project-wise report.
6. Check overall working hours and earnings.
7. Export records into CSV.

Example

Suppose a freelancer creates a website project:

* Project Name: E-commerce Website
* Client Name: ABC Company
* Hourly Rate: ₹500

The freelancer records 5 working hours.

Calculation:

Total Amount = Working Hours × Hourly Rate

Total Amount = 5 × 500 = ₹2,500

The application records the entry and includes ₹2,500 in the project’s billable total.

Future Improvements

* Add a graphical user interface using Tkinter.
* Add monthly and yearly reports.
* Add project deadlines.
* Add invoice PDF generation.
* Add user login functionality.
* Add MySQL database support.
* Add charts for working-hour analysis.

Learning Outcomes

This project helps practice:

* Python classes and objects.
* JSON data storage.
* File handling.
* Input validation.
* CSV file generation.
* Date validation.
* Data filtering and calculations.
* Modular Python programming.
