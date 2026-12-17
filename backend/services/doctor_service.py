
from models.doctor import Doctor
from storage import load_doctors, save_doctors


class DoctorManagement:

    def __init__(self):

        doctor_data = load_doctors()
        self.doctors = []

        for data in doctor_data:

            doctor = Doctor(
                data["doctor_id"],
                data["name"],
                data["specialization"],
                data["phone"],
                data["experience"]
            )

            self.doctors.append(doctor)

    # ADD DOCTOR
    def add_doctor(self, doctor):

        for d in self.doctors:
            if d.doctor_id == doctor.doctor_id:
                print("Doctor ID already exists!")
                return False

        self.doctors.append(doctor)
        self.save_data()

        print("Doctor added successfully!")
        return True

    # VIEW DOCTORS
    def view_doctors(self):

        if not self.doctors:
            print("No doctors found!")
            return []

        for doctor in self.doctors:
            doctor.display_doctor()
            print("----------------------")

        return self.doctors

    # SEARCH DOCTOR
    def search_doctor(self, doctor_id):

        for doctor in self.doctors:
            if doctor.doctor_id == doctor_id:
                print("Doctor found!")
                doctor.display_doctor()
                return doctor

        print("Doctor not found!")
        return None

    # UPDATE DOCTOR
    def update_doctor(self, doctor_id, new_name):

        for doctor in self.doctors:
            if doctor.doctor_id == doctor_id:

                doctor.name = new_name
                self.save_data()

                print("Doctor updated successfully!")
                return True

        print("Doctor not found!")
        return False

    # DELETE DOCTOR
    def delete_doctor(self, doctor_id):

        for doctor in self.doctors:
            if doctor.doctor_id == doctor_id:

                self.doctors.remove(doctor)
                self.save_data()

                print("Doctor deleted successfully!")
                return True

        print("Doctor not found!")
        return False

    # SAVE DATA
    def save_data(self):

        doctor_data = []

        for doctor in self.doctors:
            doctor_data.append(doctor.to_dict())

        save_doctors(doctor_data)
