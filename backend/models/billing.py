
class Billing:

    def __init__(self, bill_id, patient_id,
                 consultation_fee, medicine_charges,
                 other_charges):

        self.bill_id = bill_id
        self.patient_id = patient_id
        self.consultation_fee = consultation_fee
        self.medicine_charges = medicine_charges
        self.other_charges = other_charges

        # Calculate total bill
        self.total_amount = (
            consultation_fee +
            medicine_charges +
            other_charges
        )

    def display_bill(self):

        print("Bill ID:", self.bill_id)
        print("Patient ID:", self.patient_id)
        print("Consultation Fee:", self.consultation_fee)
        print("Medicine Charges:", self.medicine_charges)
        print("Other Charges:", self.other_charges)
        print("Total Amount:", self.total_amount)

    def to_dict(self):

        return {
            "bill_id": self.bill_id,
            "patient_id": self.patient_id,
            "consultation_fee": self.consultation_fee,
            "medicine_charges": self.medicine_charges,
            "other_charges": self.other_charges,
            "total_amount": self.total_amount
        }
