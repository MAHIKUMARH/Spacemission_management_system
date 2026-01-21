🛰️ Space Mission Management System
📌 Overview

The Space Mission Management System is a database-driven web application designed for a space organization to manage and monitor space missions, officers, and scientific discoveries.
The system provides a secure login, role-based access, and a clean, animated mission-control-style user interface.

This application helps track:

Upcoming, ongoing, and completed missions

Officer availability and assignments

Discoveries linked to missions and officers

🎯 Key Features
🔐 Authentication

Secure login system

Separate Admin and User roles

Role-based access control

🚀 Missions Management

Add new missions

View missions by status (Upcoming / Ongoing / Completed)

View payload details

Assign officers to missions

🧑‍🚀 Officers Management

Add new officers

View officer details (rank, specialization)

Track FREE and ASSIGNED officers

View which mission an officer is assigned to

🔬 Discoveries Management

Add new discoveries

View recent discoveries

Link discoveries to missions and officers

Automatic discovery date tracking

🎨 User Interface

Clean, modern, space-themed UI

Smooth animations and hover effects

Consistent design across all pages

Mission-control dashboard experience

🛠️ Technology Stack
Layer	Technology
Backend	Python (Flask)
Frontend	HTML, CSS, JavaScript
Database	MySQL
Authentication	Session-based
UI Theme	Space / Mission Control
📂 Project Structure
SPACE_MISSION_MANAGEMENT_SYSTEM/
│
├── app.py
├── schema.sql
├── requirements.txt
│
├── templates/
│   ├── login.html
│   ├── dashboard.html
│   ├── missions.html
│   ├── officers.html
│   ├── discoveries.html
│   └── assign.html
│
└── static/
    ├── css/
    │   ├── login.css
    │   └── super_ui.css
    └── js/

⚙️ Installation & Setup
1️⃣ Prerequisites

Python 3.x

MySQL (XAMPP / phpMyAdmin recommended)

pip (Python package manager)

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Database Setup

Open phpMyAdmin

Go to the SQL tab

Import and run:

schema.sql


This will create:

users

missions

officers

mission_assignments

discoveries

4️⃣ Configure Database Credentials

In app.py, update:

password="YOUR_MYSQL_PASSWORD"

5️⃣ Run the Application
python app.py


Open browser:

http://127.0.0.1:5000

🔑 Default Login Credentials
Role	Username	Password
Admin	admin	admin
User	user	user
🧪 How the System Works

User logs in using credentials

Dashboard provides navigation to:

Missions

Officers

Discoveries

Admin can:

Add missions

Add officers

Assign officers to missions

Add discoveries

Data is stored and retrieved from MySQL in real time

📈 Future Enhancements

Mission detail pages with timeline view

Analytics dashboard with charts

Automatic officer release on mission completion

Real-time map integration

Deployment to cloud platforms

🎓 Academic Use

This project is suitable for:

Final Year Project

SIH (Smart India Hackathon)

Internship submissions

Portfolio / Resume projects

📌 Author

Space Mission Management System
Developed using Flask and MySQL with a mission-control-style UI.