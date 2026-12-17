# Hospital Management System

A simple Hospital Management System developed using **Python, React, and JSON storage**. This project helps manage hospital records, including patients, doctors, appointments, billing, and medicine inventory.

## Project Overview

The Hospital Management System provides a user-friendly interface for managing basic hospital operations. It uses a Python backend to handle API requests and JSON files to store records.

## Features

- **Dashboard:** Displays total patients, doctors, appointments, bills, and medicines.
- **Patient Management:** Add and view patient records.
- **Doctor Management:** Add and view doctor details.
- **Appointment Management:** Book and view appointments.
- **Billing Management:** Create and view patient bills.
- **Medicine Inventory:** Add and view medicine stock details.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| React.js | Frontend development |
| JavaScript | Frontend functionality |
| HTML and CSS | User interface |
| JSON | Data storage |
| Vite | Frontend development server |
| Git and GitHub | Version control |

## Project Structure

```text
Hospital Management System/
│
├── backend/
│   ├── data/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── main.py
│   ├── server.py
│   └── storage.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── index.html
│
├── screenshots/
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Hospital-Management-System.git
```

### 2. Open the project folder

```bash
cd Hospital-Management-System
```

### 3. Start the Python backend

```bash
cd backend
python server.py
```

Backend URL:

```text
http://127.0.0.1:8001
```

### 4. Start the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite, usually:

```text
http://localhost:5173
```

## Backend API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/patients` | View patients |
| POST | `/api/patients` | Add patient |
| GET | `/api/doctors` | View doctors |
| POST | `/api/doctors` | Add doctor |
| GET | `/api/appointments` | View appointments |
| POST | `/api/appointments` | Add appointment |
| GET | `/api/bills` | View bills |
| POST | `/api/bills` | Create bill |
| GET | `/api/medicines` | View medicines |
| POST | `/api/medicines` | Add medicine |

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Patient Management
![Patient Management](screenshots/patients.png)

### Doctor Management
![Doctor Management](screenshots/doctors.png)

### Appointment Management
![Appointment Management](screenshots/appointments.png)

### Billing Management
![Billing Management](screenshots/billing.png)

### Medicine Inventory
![Medicine Inventory](screenshots/medicines.png)

## Data Storage

The project uses JSON files to store hospital records. The backend manages data for:

- Patients
- Doctors
- Appointments
- Bills
- Medicines

## Future Improvements

- Edit and delete records.
- User login and authentication.
- Database integration using MySQL or PostgreSQL.
- Generate downloadable bills and reports.

## Author

**YOUR NAME**

## Project Status

Completed – College Project

