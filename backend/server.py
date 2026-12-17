
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse


from storage import (
    load_patients, save_patients,
    load_doctors, save_doctors,
    load_appointments, save_appointments,
    load_bills, save_bills,
    load_medicines, save_medicines
)


MODULES = {
    "patients": {
        "load": load_patients,
        "save": save_patients,
        "id": "patient_id",
        "required": ["patient_id", "name", "age", "gender", "disease"],
        "fields": ["patient_id", "name", "age", "gender", "disease"]
    },
    "doctors": {
        "load": load_doctors,
        "save": save_doctors,
        "id": "doctor_id",
        "required": [
            "doctor_id", "name", "specialization", "phone", "experience"
        ],
        "fields": [
            "doctor_id", "name", "specialization", "phone", "experience"
        ]
    },
    "appointments": {
        "load": load_appointments,
        "save": save_appointments,
        "id": "appointment_id",
        "required": [
            "appointment_id", "patient_id", "doctor_id", "date", "time"
        ],
        "fields": [
            "appointment_id", "patient_id", "doctor_id",
            "date", "time", "status"
        ]
    },
    "bills": {
        "load": load_bills,
        "save": save_bills,
        "id": "bill_id",
        "required": [
            "bill_id", "patient_id", "consultation_fee",
            "medicine_charges", "other_charges"
        ],
        "fields": [
            "bill_id", "patient_id", "consultation_fee",
            "medicine_charges", "other_charges", "total_amount"
        ]
    },
    "medicines": {
        "load": load_medicines,
        "save": save_medicines,
        "id": "medicine_id",
        "required": [
            "medicine_id", "name", "category",
            "quantity", "price", "expiry_date"
        ],
        "fields": [
            "medicine_id", "name", "category",
            "quantity", "price", "expiry_date"
        ]
    }
}


class HospitalHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, PUT, DELETE, OPTIONS"
        )
        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type"
        )
        self.end_headers()
        self.wfile.write(response)

    def get_body(self):
        length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(length)

        try:
            data = json.loads(raw_data.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            raise ValueError("Invalid JSON data")

        if not isinstance(data, dict):
            raise ValueError("Request must be a JSON object")

        return data

    def get_route(self):
        parts = urlparse(self.path).path.strip("/").split("/")

        if len(parts) not in (2, 3) or parts[0] != "api":
            return None, None

        module = parts[1]
        record_id = parts[2] if len(parts) == 3 else None

        if module not in MODULES:
            return None, None

        return module, record_id

    def validate(self, module, data, updating=False):
        config = MODULES[module]

        if not isinstance(data, dict):
            raise ValueError("Invalid data")

        if set(data) - set(config["fields"]):
            raise ValueError("Unknown field supplied")

        if not updating:
            missing = set(config["required"]) - set(data)

            if missing:
                raise ValueError(
                    "Missing fields: " + ", ".join(sorted(missing))
                )

        id_field = config["id"]

        if id_field in data:
            try:
                value = int(data[id_field])
            except (ValueError, TypeError):
                raise ValueError("ID must be a positive integer")

            if isinstance(data[id_field], bool) or value <= 0:
                raise ValueError("ID must be positive")

            data[id_field] = value

        for field in ("patient_id", "doctor_id"):
            if field in data:
                try:
                    value = int(data[field])
                except (ValueError, TypeError):
                    raise ValueError(field + " must be an integer")

                if isinstance(data[field], bool) or value <= 0:
                    raise ValueError(field + " must be positive")

                data[field] = value

        string_fields = [
            "name", "gender", "disease", "specialization",
            "phone", "date", "time", "status",
            "category", "expiry_date"
        ]

        for field in string_fields:
            if field in data:
                if not isinstance(data[field], str) or not data[field].strip():
                    raise ValueError(field + " cannot be empty")
                data[field] = data[field].strip()

        if "age" in data:
            try:
                data["age"] = int(data["age"])
            except (ValueError, TypeError):
                raise ValueError("Age must be a number")

            if data["age"] <= 0:
                raise ValueError("Age must be positive")

        if "experience" in data:
            try:
                data["experience"] = float(data["experience"])
            except (ValueError, TypeError):
                raise ValueError("Experience must be a number")

            if data["experience"] < 0:
                raise ValueError("Experience cannot be negative")

        if "quantity" in data:
            try:
                data["quantity"] = int(data["quantity"])
            except (ValueError, TypeError):
                raise ValueError("Quantity must be a whole number")

            if data["quantity"] < 0:
                raise ValueError("Quantity cannot be negative")

        if "price" in data:
            try:
                data["price"] = float(data["price"])
            except (ValueError, TypeError):
                raise ValueError("Price must be a number")

            if data["price"] < 0:
                raise ValueError("Price cannot be negative")

        if module == "bills":
            amount_fields = [
                "consultation_fee",
                "medicine_charges",
                "other_charges"
            ]

            for field in amount_fields:
                if field in data:
                    try:
                        data[field] = float(data[field])
                    except (ValueError, TypeError):
                        raise ValueError(field + " must be a number")

                    if data[field] < 0:
                        raise ValueError(field + " cannot be negative")

            if not updating or any(field in data for field in amount_fields):
                data["total_amount"] = sum(
                    float(data.get(field, 0))
                    for field in amount_fields
                )

        if module == "appointments" and not data.get("status"):
            data["status"] = "Booked"

        return data

    def check_references(self, module, data):
        if module == "appointments":
            patient_ids = [p["patient_id"] for p in load_patients()]
            doctor_ids = [d["doctor_id"] for d in load_doctors()]

            if data["patient_id"] not in patient_ids:
                raise ValueError("Patient does not exist")

            if data["doctor_id"] not in doctor_ids:
                raise ValueError("Doctor does not exist")

        elif module == "bills":
            patient_ids = [p["patient_id"] for p in load_patients()]

            if data["patient_id"] not in patient_ids:
                raise ValueError("Patient does not exist")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, PUT, DELETE, OPTIONS"
        )
        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type"
        )
        self.end_headers()

    # GET records
    def do_GET(self):
        module, record_id = self.get_route()

        if not module:
            self.send_json(404, {"message": "API route not found"})
            return

        try:
            config = MODULES[module]
            records = config["load"]()

            if record_id:
                record_id = int(record_id)

                for record in records:
                    if record[config["id"]] == record_id:
                        self.send_json(200, record)
                        return

                self.send_json(404, {"message": "Record not found"})
                return

            self.send_json(200, records)

        except ValueError:
            self.send_json(400, {"message": "Invalid ID"})

    # POST new records
    def do_POST(self):
        module, record_id = self.get_route()

        if not module or record_id:
            self.send_json(404, {"message": "API route not found"})
            return

        try:
            data = self.validate(module, self.get_body())
            self.check_references(module, data)

            config = MODULES[module]
            records = config["load"]()
            id_field = config["id"]

            if any(r[id_field] == data[id_field] for r in records):
                self.send_json(409, {"message": "ID already exists"})
                return

            records.append(data)
            config["save"](records)

            self.send_json(201, {
                "message": "Record added successfully",
                "record": data
            })

        except (ValueError, TypeError, KeyError) as error:
            self.send_json(400, {"message": str(error)})

    # PUT update records
    def do_PUT(self):
        module, record_id = self.get_route()

        if not module or not record_id:
            self.send_json(404, {"message": "API route not found"})
            return

        try:
            record_id = int(record_id)
            config = MODULES[module]
            records = config["load"]()
            id_field = config["id"]

            for index, record in enumerate(records):
                if record[id_field] == record_id:
                    updates = self.get_body()

                    if id_field in updates:
                        if int(updates[id_field]) != record_id:
                            raise ValueError("Record ID cannot be changed")

                    updated = record.copy()
                    updated.update(updates)

                    updated = self.validate(
                        module, updated, updating=True
                    )
                    self.check_references(module, updated)

                    records[index] = updated
                    config["save"](records)

                    self.send_json(200, {
                        "message": "Record updated successfully",
                        "record": updated
                    })
                    return

            self.send_json(404, {"message": "Record not found"})

        except (ValueError, TypeError, KeyError) as error:
            self.send_json(400, {"message": str(error)})

    # DELETE records
    def do_DELETE(self):
        module, record_id = self.get_route()

        if not module or not record_id:
            self.send_json(404, {"message": "API route not found"})
            return

        try:
            record_id = int(record_id)
            config = MODULES[module]
            records = config["load"]()
            id_field = config["id"]

            updated_records = [
                r for r in records if r[id_field] != record_id
            ]

            if len(updated_records) == len(records):
                self.send_json(404, {"message": "Record not found"})
                return

            config["save"](updated_records)

            self.send_json(200, {
                "message": "Record deleted successfully"
            })

        except ValueError:
            self.send_json(400, {"message": "Invalid ID"})


if __name__ == "__main__":
    try:
        server = HTTPServer(("127.0.0.1", 8001), HospitalHandler)

        print("Hospital Management API is running!")
        print("Server: http://127.0.0.1:8001")
        print("Press CTRL+C to stop the server.")

        server.serve_forever()

    except OSError as error:
        print("Server could not start:", error)

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        if "server" in globals():
            server.server_close()
