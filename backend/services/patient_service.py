
from models.patient import Patient
from storage import load_patients, save_patients


class PatientManagement:

    def __init__(self):

        # Load existing records from JSON
        patient_data = load_patients()

        self.patients = []

        for data in patient_data:

            patient = Patient(
                data["patient_id"],
                data["name"],
                data["age"],
                data["gender"],
                data["disease"]
            )

            self.patients.append(patient)


    # 1. ADD PATIENT
    def add_patient(self, patient):

        for p in self.patients:

            if p.patient_id == patient.patient_id:

                print("Patient ID already exists!")
                return

        self.patients.append(patient)

        # Save updated records
        self.save_data()

        print("Patient added successfully!")


    # 2. VIEW PATIENTS
    def view_patients(self):

        if not self.patients:

            print("No patients found!")
            return

        for patient in self.patients:

            patient.display_patient()

            print("------------------------")


    # 3. SEARCH PATIENT
    def search_patient(self, patient_id):

        for patient in self.patients:

            if patient.patient_id == patient_id:

                print("Patient found!")

                patient.display_patient()

                return

        print("Patient not found!")


    # 4. UPDATE PATIENT
    def update_patient(self, patient_id, new_name):

        for patient in self.patients:

            if patient.patient_id == patient_id:

                patient.name = new_name

                self.save_data()

                print("Patient updated successfully!")

                return

        print("Patient not found!")


    # 5. DELETE PATIENT
    def delete_patient(self, patient_id):

        for patient in self.patients:

            if patient.patient_id == patient_id:

                self.patients.remove(patient)

                self.save_data()

                print("Patient deleted successfully!")

                return

        print("Patient not found!")


    # SAVE DATA
    def save_data(self):

        patient_data = []

        for patient in self.patients:

            patient_data.append(patient.to_dict())

        save_patients(patient_data)
