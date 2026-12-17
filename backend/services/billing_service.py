
from models.billing import Billing
from storage import load_bills, save_bills


class BillingManagement:

    def __init__(self, patient_management):

        self.patient_management = patient_management

        bill_data = load_bills()
        self.bills = []

        for data in bill_data:

            bill = Billing(
                data["bill_id"],
                data["patient_id"],
                data["consultation_fee"],
                data["medicine_charges"],
                data["other_charges"]
            )

            self.bills.append(bill)

    def add_bill(self, bill):

        for b in self.bills:

            if b.bill_id == bill.bill_id:
                print("Bill ID already exists!")
                return

        patient_found = False

        for patient in self.patient_management.patients:

            if patient.patient_id == bill.patient_id:
                patient_found = True
                break

        if not patient_found:
            print("Patient ID does not exist!")
            return

        self.bills.append(bill)

        self.save_data()

        print("Bill generated successfully!")

    def view_bills(self):

        if not self.bills:
            print("No bills found!")
            return

        for bill in self.bills:

            bill.display_bill()
            print("----------------------")

    def search_bill(self, bill_id):

        for bill in self.bills:

            if bill.bill_id == bill_id:

                print("Bill found!")
                bill.display_bill()
                return

        print("Bill not found!")

    def update_bill(self, bill_id, consultation_fee,
                    medicine_charges, other_charges):

        for bill in self.bills:

            if bill.bill_id == bill_id:

                bill.consultation_fee = consultation_fee
                bill.medicine_charges = medicine_charges
                bill.other_charges = other_charges

                bill.total_amount = (
                    consultation_fee +
                    medicine_charges +
                    other_charges
                )

                self.save_data()

                print("Bill updated successfully!")
                return

        print("Bill not found!")

    def delete_bill(self, bill_id):

        for bill in self.bills:

            if bill.bill_id == bill_id:

                self.bills.remove(bill)

                self.save_data()

                print("Bill deleted successfully!")
                return

        print("Bill not found!")

    def save_data(self):

        bill_data = []

        for bill in self.bills:
            bill_data.append(bill.to_dict())

        save_bills(bill_data)
