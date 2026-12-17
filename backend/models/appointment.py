
class Appointment:

    def __init__(
        self,
        appointment_id,
        patient_id,
        doctor_id,
        date,
        time,
        status
    ):

        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.time = time
        self.status = status

    def display_appointment(self):

        print("Appointment ID:", self.appointment_id)
        print("Patient ID:", self.patient_id)
        print("Doctor ID:", self.doctor_id)
        print("Date:", self.date)
        print("Time:", self.time)
        print("Status:", self.status)

    def to_dict(self):

        return {
            "appointment_id": self.appointment_id,
            "patient_id": self.patient_id,
            "doctor_id": self.doctor_id,
            "date": self.date,
            "time": self.time,
            "status": self.status
        }
if __name__ == "__main__":

    appointment1 = Appointment(
        301,
        101,
        201,
        "2026-12-20",
        "10:30 AM",
        "Scheduled"
    )

    appointment1.display_appointment()

    print(appointment1.to_dict())

    appointment_management = AppointmentManagement(
    patient_management,
    doctor_management
)