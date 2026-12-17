
import json
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

# Create data folder if it does not exist
DATA_DIR.mkdir(exist_ok=True)

# JSON file paths
PATIENT_FILE = DATA_DIR / "patients.json"
DOCTOR_FILE = DATA_DIR / "doctors.json"
APPOINTMENT_FILE = DATA_DIR / "appointments.json"
BILL_FILE = DATA_DIR / "bills.json"
MEDICINE_FILE = DATA_DIR / "medicines.json"


# Common function to load JSON data
def load_data(file_path):

    if not file_path.exists():
        save_data(file_path, [])
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"{file_path.name} must contain a JSON list")

        return data

    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {file_path.name}") from error


# Common function to save JSON data
def save_data(file_path, data):

    if not isinstance(data, list):
        raise ValueError("Data must be a list")

    DATA_DIR.mkdir(exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"{file_path.stem.capitalize()} data saved successfully!")


# -------------------------
# PATIENT FUNCTIONS
# -------------------------

def load_patients():
    return load_data(PATIENT_FILE)


def save_patients(patients):
    save_data(PATIENT_FILE, patients)


# -------------------------
# DOCTOR FUNCTIONS
# -------------------------

def load_doctors():
    return load_data(DOCTOR_FILE)


def save_doctors(doctors):
    save_data(DOCTOR_FILE, doctors)


# -------------------------
# APPOINTMENT FUNCTIONS
# -------------------------

def load_appointments():
    return load_data(APPOINTMENT_FILE)


def save_appointments(appointments):
    save_data(APPOINTMENT_FILE, appointments)


# -------------------------
# BILLING FUNCTIONS
# -------------------------

def load_bills():
    return load_data(BILL_FILE)


def save_bills(bills):
    save_data(BILL_FILE, bills)


# -------------------------
# MEDICINE FUNCTIONS
# -------------------------

def load_medicines():
    return load_data(MEDICINE_FILE)


def save_medicines(medicines):
    save_data(MEDICINE_FILE, medicines)
