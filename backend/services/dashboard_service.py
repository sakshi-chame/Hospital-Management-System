
from storage import (
    load_patients,
    load_doctors,
    load_appointments,
    load_bills,
    load_medicines
)


class Dashboard:

    def show_dashboard(self):

        # Load all records
        patients = load_patients()
        doctors = load_doctors()
        appointments = load_appointments()
        bills = load_bills()
        medicines = load_medicines()

        # Display dashboard
        print("\n====================================")
        print("       HOSPITAL DASHBOARD")
        print("====================================")

        print("Total Patients:", len(patients))
        print("Total Doctors:", len(doctors))
        print("Total Appointments:", len(appointments))
        print("Total Bills:", len(bills))
        print("Total Medicine Records:", len(medicines))

        # Calculate total recorded bill amount
        total_revenue = 0

        for bill in bills:
            total_revenue += float(bill["total_amount"])

        print("------------------------------------")
        print("Total Recorded Bill Amount: ₹", total_revenue)

        print("====================================")
