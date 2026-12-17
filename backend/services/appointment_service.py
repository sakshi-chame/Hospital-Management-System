
class Doctor:

    def __init__(self, doctor_id, name, specialization, phone, experience):

        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.phone = phone
        self.experience = experience

    def display_doctor(self):

        print("Doctor ID:", self.doctor_id)
        print("Name:", self.name)
        print("Specialization:", self.specialization)
        print("Phone:", self.phone)
        print("Experience:", self.experience, "years")

    def to_dict(self):

        return {
            "doctor_id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "phone": self.phone,
            "experience": self.experience
        }
