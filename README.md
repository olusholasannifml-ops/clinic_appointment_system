
# Techsan Clinic
## Clinic Appointment & Patient Management System

### 1. Project Overview

Techsan Clinic is a web-based Clinic Appointment and Patient
Management System developed using Python, Flask and a relational
database.

The application is designed to support the management of doctors,
medical specialties, patients and appointments within a healthcare
environment.

This project forms part of my Software Development Academy
capstone assignment.

### 2. Project Objectives

- Develop a functional database-driven web application.
- Implement database models using SQLAlchemy ORM.
- Establish relationships between database tables.
- Implement doctor management using CRUD operations.
- Enable users to search and filter doctors.
- Implement database migrations.
- Apply basic application security and data validation.
- Establish a foundation for patient appointment management.

### 3. Implemented Features

#### Public Interface

- Home page
- Doctors listing page
- Medical specialties page
- Contact page
- Doctor search by first name or surname
- Doctor filtering by medical specialty
- Doctor availability display

#### Administrator Interface

- Administrator authentication
- Register new doctors
- View registered doctors
- Update doctor information
- Delete doctor records
- Form validation
- Duplicate email and licence number prevention
- Success and error notifications
- CSRF protection

#### Database Management

- Specialty records
- Doctor records
- Patient records
- Appointment records
- Consultation fee field
- Primary and foreign keys
- One-to-many relationships
- Database migrations
- Sample data population

### 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | Website styling |
| Jinja2 | Dynamic HTML templates |
| MySQL/MariaDB | Relational database |
| SQLAlchemy | Object Relational Mapping |
| Flask-Migrate | Database migrations |
| Flask-WTF | Form management and CSRF protection |
| XAMPP | Local database server |
| phpMyAdmin | Database administration |
| VS Code | Code development |
| Git and GitHub | Version control |

### 5. Database Structure

The application contains four main database tables:

#### Specialties

Stores information about medical specialties.

#### Doctors

Stores doctor information, medical specialty, contact details,
licence number, availability and consultation fee.

#### Patients

Stores patient identification and contact information.

#### Appointments

Stores appointment information, including the assigned doctor,
patient, appointment date, time, reason and status.

### 6. Database Relationships

- One Specialty can have many Doctors.
- One Doctor can have many Appointments.
- One Patient can have many Appointments.

### 7. Appointment Statuses

The appointment model supports the following statuses:

- Pending
- Accepted
- Rejected
- Cancelled
- Completed

### 8. Project Structure

    clinic_appointment_system/
    |
    |-- app/
    |   |-- __init__.py
    |   |-- models.py
    |   |-- routes.py
    |   |-- forms.py
    |   |-- static/
    |   |   |-- style.css
    |   |-- templates/
    |       |-- base.html
    |       |-- navbar.html
    |       |-- footer.html
    |       |-- home.html
    |       |-- doctors.html
    |       |-- specialties.html
    |       |-- contact.html
    |       |-- admin_doctors.html
    |       |-- doctor_form.html
    |
    |-- migrations/
    |-- config.py
    |-- run.py
    |-- seed.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

### 9. Installation and Configuration

#### Step 1: Create a Virtual Environment

Open PowerShell inside the project directory.

    python -m venv venv

#### Step 2: Activate the Virtual Environment

    .\venv\Scripts\Activate.ps1

#### Step 3: Install Dependencies

    python -m pip install -r requirements.txt

#### Step 4: Start the Database Server

Open XAMPP Control Panel and start Apache and MySQL.

The local XAMPP installation uses MariaDB, which is compatible
with the MySQL database connection used in this project.

#### Step 5: Create the Database

Open phpMyAdmin:

    http://localhost/phpmyadmin

Create a database named:

    techsan_clinic_db

The database connection is configured in config.py.

The default configuration uses a local database account for
development purposes only.

#### Step 6: Configure Environment Variables

Run the following commands in PowerShell:

    $env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"

    $env:ADMIN_USERNAME = 'admin'

    $env:ADMIN_PASSWORD = Read-Host 'Enter password' -MaskInput

These variables must be configured again when a new PowerShell
session is opened.

#### Step 7: Apply Database Migrations

    python -m flask --app run db upgrade

#### Step 8: Populate Sample Data

    python seed.py

The seed script populates the database with five medical
specialties and eight sample doctors.

#### Step 9: Run the Application

    python run.py

Open the following address in a web browser:

    http://127.0.0.1:5000

### 10. Application Routes

| Route | Description |
|---|---|
| / | Home page |
| /doctors | Doctors listing |
| /specialties | Medical specialties |
| /contact | Contact page |
| /admin/doctors | Manage doctors |
| /admin/doctors/add | Register a doctor |
| /admin/doctors/edit/<doctor_id> | Edit doctor information |
| /admin/doctors/delete/<doctor_id> | Delete doctor record |

The delete route accepts POST requests only.

Administrator routes require authentication.

### 11. Database Migrations

Three database migrations have been implemented:

1. Creation of specialties and doctors tables.
2. Creation of patients and appointments tables.
3. Addition of the consultation fee field to the doctors table.

These migrations allow the database structure to be maintained
and reproduced without manually creating the individual tables.

### 12. Security Features

The application implements the following security measures:

- Administrator authentication
- Environment variables for application credentials
- CSRF protection
- Form input validation
- Database integrity constraints
- Unique email and licence number constraints
- POST requests for record deletion
- Database transaction rollback when integrity errors occur
- Git exclusion of virtual environments and environment files

The current authentication and database configuration are
intended for local development and educational purposes.
Additional security controls are required before production
deployment.

### 13. Testing

The following functionalities have been tested:

- Database connectivity
- Database migrations
- Database relationships
- Sample data population
- Doctor registration
- Doctor information update
- Doctor deletion
- Duplicate record prevention
- Administrator authentication
- CSRF protection
- Doctor searching and filtering
- Patient and appointment model relationships
- Consultation fee database field
- Website navigation

### 14. Current Limitations

The current version provides a database foundation for patient
and appointment management.

Patient registration and appointment booking through the public
website have not yet been implemented.

The consultation fee field is currently implemented at the
database level.

Sample patient and appointment records were created during
database testing and are not currently included in the seed
script.

### 15. Future Improvements

- Patient registration and authentication
- Online appointment booking
- Appointment approval and cancellation
- Doctor appointment scheduling
- Administrator dashboard
- Consultation fee management interface
- Email and SMS notifications
- Role-based access control
- Appointment reporting and analytics
- Production deployment

### 16. Developer Information

Developer: Olushola Sanni

Project Name: Techsan Clinic

Project Type: Software Development Capstone Project

Development Year: 2026

### 17. Disclaimer

This application was developed for educational and demonstration
purposes. Sample records are fictional and should not be treated
as actual medical or patient information.
