
from models.patient import Patient
from services.patient_service import PatientManagement

from models.doctor import Doctor
from services.doctor_service import DoctorManagement

from models.appointment import Appointment
from services.appointment_service import AppointmentManagement

from models.billing import Billing
from services.billing_service import BillingManagement

from models.medicine import Medicine
from services.medicine_service import MedicineManagement

from services.dashboard_service import Dashboard
# --------------------------------
# INPUT VALIDATION FUNCTIONS
# --------------------------------

def get_positive_integer(message):

    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a number greater than zero!")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_non_negative_float(message):

    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Value cannot be negative!")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_non_empty_text(message):

    while True:
        value = input(message).strip()

        if value == "":
            print("This field cannot be empty!")
        else:
            return value

# --------------------------------
# CREATE MANAGEMENT OBJECTS
# --------------------------------

patient_management = PatientManagement()
doctor_management = DoctorManagement()

appointment_management = AppointmentManagement(
    patient_management,
    doctor_management
)

billing_management = BillingManagement(patient_management)

medicine_management = MedicineManagement()

dashboard = Dashboard()


# --------------------------------
# MAIN MENU
# --------------------------------

while True:

    print("\n========================================")
    print("       HOSPITAL MANAGEMENT SYSTEM")
    print("========================================")

    print("\n--- PATIENT MANAGEMENT ---")
    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")

    print("\n--- DOCTOR MANAGEMENT ---")
    print("6. Add Doctor")
    print("7. View All Doctors")
    print("8. Search Doctor")
    print("9. Update Doctor")
    print("10. Delete Doctor")

    print("\n--- APPOINTMENT MANAGEMENT ---")
    print("11. Add Appointment")
    print("12. View All Appointments")
    print("13. Search Appointment")
    print("14. Update Appointment")
    print("15. Delete Appointment")

    print("\n--- BILLING MANAGEMENT ---")
    print("16. Add Bill")
    print("17. View All Bills")
    print("18. Search Bill")
    print("19. Update Bill")
    print("20. Delete Bill")

    print("\n--- MEDICINE INVENTORY MANAGEMENT ---")
    print("21. Add Medicine")
    print("22. View All Medicines")
    print("23. Search Medicine")
    print("24. Update Medicine")
    print("25. Delete Medicine")

    print("\n--- DASHBOARD ---")
    print("26. View Hospital Dashboard")

    print("\n27. Exit")

    print("\n========================================")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue


    # --------------------------------
    # PATIENT MANAGEMENT
    # --------------------------------

   
    if choice == 1:

        patient_id = get_positive_integer("Enter Patient ID: ")
        name = get_non_empty_text("Enter Patient Name: ")
        age = get_positive_integer("Enter Age: ")
        gender = get_non_empty_text("Enter Gender: ")
        disease = get_non_empty_text("Enter Disease: ")

        patient = Patient(
            patient_id, name, age, gender, disease
        )

        patient_management.add_patient(patient)


    elif choice == 2:

        patient_management.view_patients()


    elif choice == 3:

        patient_id = int(input("Enter Patient ID: "))
        patient_management.search_patient(patient_id)


    elif choice == 4:

        patient_id = int(input("Enter Patient ID: "))
        new_name = input("Enter New Patient Name: ")

        patient_management.update_patient(
            patient_id, new_name
        )


    elif choice == 5:

        patient_id = int(input("Enter Patient ID: "))
        patient_management.delete_patient(patient_id)


    # --------------------------------
    # DOCTOR MANAGEMENT
    # --------------------------------

    elif choice == 6:
        doctor_id = get_positive_integer("Enter Doctor ID: ")
        name = get_non_empty_text("Enter Doctor Name: ")
        specialization = get_non_empty_text("Enter Specialization: ")
        phone = get_non_empty_text("Enter Phone Number: ")
        experience = get_positive_integer("Enter Experience: ")

        doctor = Doctor(
            doctor_id, name, specialization, phone, experience
        )

        doctor_management.add_doctor(doctor)

    elif choice == 7:

        doctor_management.view_doctors()


    elif choice == 8:

        doctor_id = int(input("Enter Doctor ID: "))
        doctor_management.search_doctor(doctor_id)


    elif choice == 9:

        doctor_id = int(input("Enter Doctor ID: "))
        new_name = input("Enter New Doctor Name: ")

        doctor_management.update_doctor(
            doctor_id, new_name
        )


    elif choice == 10:

        doctor_id = int(input("Enter Doctor ID: "))
        doctor_management.delete_doctor(doctor_id)


    # --------------------------------
    # APPOINTMENT MANAGEMENT
    # --------------------------------

    elif choice == 11:

        appointment_id = get_positive_integer("Enter Appointment ID: ")
        patient_id = get_positive_integer("Enter Patient ID: ")
        doctor_id = get_positive_integer("Enter Doctor ID: ")

        date = get_non_empty_text("Enter Appointment Date (YYYY-MM-DD): ")
        time = get_non_empty_text("Enter Appointment Time: ")
        status = get_non_empty_text("Enter Status: ")

        appointment = Appointment(
            appointment_id,
            patient_id,
            doctor_id,
            date,
            time,
            status
        )

        appointment_management.add_appointment(appointment)

    elif choice == 12:

        appointment_management.view_appointments()


    elif choice == 13:

        appointment_id = int(input("Enter Appointment ID: "))
        appointment_management.search_appointment(appointment_id)


    elif choice == 14:

        appointment_id = int(input("Enter Appointment ID: "))
        new_date = input("Enter New Date: ")
        new_time = input("Enter New Time: ")
        new_status = input("Enter New Status: ")

        appointment_management.update_appointment(
            appointment_id,
            new_date,
            new_time,
            new_status
        )


    elif choice == 15:

        appointment_id = int(input("Enter Appointment ID: "))
        appointment_management.delete_appointment(appointment_id)


    # --------------------------------
    # BILLING MANAGEMENT
    # --------------------------------

    elif choice == 16:

        bill_id = get_positive_integer("Enter Bill ID: ")
        patient_id = get_positive_integer("Enter Patient ID: ")

        consultation_fee = get_non_negative_float(
            "Enter Consultation Fee: "
        )

        medicine_charges = get_non_negative_float(
            "Enter Medicine Charges: "
        )

        other_charges = get_non_negative_float(
            "Enter Other Charges: "
        )

        bill = Billing(
            bill_id,
            patient_id,
            consultation_fee,
            medicine_charges,
            other_charges
        )

        billing_management.add_bill(bill)


    elif choice == 17:

        billing_management.view_bills()


    elif choice == 18:

        bill_id = int(input("Enter Bill ID: "))
        billing_management.search_bill(bill_id)


    elif choice == 19:

        bill_id = int(input("Enter Bill ID: "))

        consultation_fee = float(input("Enter New Consultation Fee: "))
        medicine_charges = float(input("Enter New Medicine Charges: "))
        other_charges = float(input("Enter New Other Charges: "))

        billing_management.update_bill(
            bill_id,
            consultation_fee,
            medicine_charges,
            other_charges
        )


    elif choice == 20:

        bill_id = int(input("Enter Bill ID: "))
        billing_management.delete_bill(bill_id)


    # --------------------------------
    # MEDICINE INVENTORY MANAGEMENT
    # --------------------------------

    elif choice == 21:

        medicine_id = get_positive_integer("Enter Medicine ID: ")
        name = get_non_empty_text("Enter Medicine Name: ")
        category = get_non_empty_text("Enter Category: ")

        quantity = get_positive_integer(
            "Enter Available Quantity: "
        )

        price = get_non_negative_float("Enter Price: ")

        expiry_date = get_non_empty_text(
            "Enter Expiry Date (YYYY-MM-DD): "
        )

        medicine = Medicine(
            medicine_id,
            name,
            category,
            quantity,
            price,
            expiry_date
        )

        medicine_management.add_medicine(medicine)


    elif choice == 22:

        medicine_management.view_medicines()


    elif choice == 23:

        medicine_id = int(input("Enter Medicine ID: "))
        medicine_management.search_medicine(medicine_id)


    elif choice == 24:

        medicine_id = int(input("Enter Medicine ID: "))
        new_quantity = int(input("Enter New Quantity: "))
        new_price = float(input("Enter New Price: "))

        medicine_management.update_medicine(
            medicine_id,
            new_quantity,
            new_price
        )


    elif choice == 25:

        medicine_id = int(input("Enter Medicine ID: "))
        medicine_management.delete_medicine(medicine_id)


    # --------------------------------
    # DASHBOARD
    # --------------------------------

    elif choice == 26:

        dashboard.show_dashboard()


    # --------------------------------
    # EXIT
    # --------------------------------

    elif choice == 27:

        print("\nThank you for using Hospital Management System!")
        break


    else:

        print("Invalid choice! Please select a number from 1 to 27.")
