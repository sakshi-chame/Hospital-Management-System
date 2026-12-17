
from models.medicine import Medicine
from storage import load_medicines, save_medicines


class MedicineManagement:

    def __init__(self):

        medicine_data = load_medicines()
        self.medicines = []

        for data in medicine_data:

            medicine = Medicine(
                data["medicine_id"],
                data["name"],
                data["category"],
                data["quantity"],
                data["price"],
                data["expiry_date"]
            )

            self.medicines.append(medicine)

    # ADD MEDICINE
    def add_medicine(self, medicine):

        for m in self.medicines:

            if m.medicine_id == medicine.medicine_id:
                print("Medicine ID already exists!")
                return

        self.medicines.append(medicine)

        self.save_data()

        print("Medicine added successfully!")

    # VIEW MEDICINES
    def view_medicines(self):

        if not self.medicines:
            print("No medicines found!")
            return

        for medicine in self.medicines:

            medicine.display_medicine()
            print("----------------------")

    # SEARCH MEDICINE
    def search_medicine(self, medicine_id):

        for medicine in self.medicines:

            if medicine.medicine_id == medicine_id:

                print("Medicine found!")
                medicine.display_medicine()
                return

        print("Medicine not found!")

    # UPDATE MEDICINE
    def update_medicine(self, medicine_id, new_quantity, new_price):

        for medicine in self.medicines:

            if medicine.medicine_id == medicine_id:

                medicine.quantity = new_quantity
                medicine.price = new_price

                self.save_data()

                print("Medicine updated successfully!")
                return

        print("Medicine not found!")

    # DELETE MEDICINE
    def delete_medicine(self, medicine_id):

        for medicine in self.medicines:

            if medicine.medicine_id == medicine_id:

                self.medicines.remove(medicine)

                self.save_data()

                print("Medicine deleted successfully!")
                return

        print("Medicine not found!")

    # SAVE DATA
    def save_data(self):

        medicine_data = []

        for medicine in self.medicines:

            medicine_data.append(medicine.to_dict())

        save_medicines(medicine_data)
