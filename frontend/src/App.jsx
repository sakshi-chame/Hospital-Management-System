
import { useEffect, useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8001/api";

function App() {
  const [activePage, setActivePage] = useState("Dashboard");

  const [patients, setPatients] = useState([]);
  const [doctors, setDoctors] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [bills, setBills] = useState([]);
  const [medicines, setMedicines] = useState([]);

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("success");

  const [form, setForm] = useState({});

  const modules = [
    { name: "Patients", key: "patients", setter: setPatients },
    { name: "Doctors", key: "doctors", setter: setDoctors },
    { name: "Appointments", key: "appointments", setter: setAppointments },
    { name: "Billing", key: "bills", setter: setBills },
    { name: "Medicine Inventory", key: "medicines", setter: setMedicines }
  ];

  const menuItems = [
    "Dashboard",
    "Patients",
    "Doctors",
    "Appointments",
    "Billing",
    "Medicine Inventory"
  ];

  async function loadModule(key, setter) {
    const response = await fetch(`${API}/${key}`);
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.message || data.error || "Unable to load data");
    }

    setter(Array.isArray(data) ? data : []);
  }

  async function loadAllData() {
    try {
      setLoading(true);

      await Promise.all(
        modules.map((module) =>
          loadModule(module.key, module.setter)
        )
      );
    } catch (error) {
      setMessage(error.message);
      setMessageType("error");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadAllData();
  }, []);

  function updateForm(event) {
    setForm({
      ...form,
      [event.target.name]: event.target.value
    });
  }

  function showMessage(text, type = "success") {
    setMessage(text);
    setMessageType(type);
  }

  async function handleSubmit(event, key, idField) {
    event.preventDefault();

    try {
      const record = { ...form };

      Object.keys(record).forEach((field) => {
        if (
          ["patient_id", "doctor_id", "age", "experience",
           "quantity", "medicine_id", "bill_id",
           "appointment_id"].includes(field)
        ) {
          record[field] = Number(record[field]);
        }

        if (
          ["consultation_fee", "medicine_charges",
           "other_charges", "price"].includes(field)
        ) {
          record[field] = Number(record[field]);
        }
      });

      const response = await fetch(`${API}/${key}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(record)
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.message || result.error || "Unable to save record");
      }

      showMessage("Record added successfully!");
      setForm({});
      await loadAllData();

    } catch (error) {
      showMessage(error.message, "error");
    }
  }

  function inputField(name, placeholder, type = "text", required = true) {
    return (
      <input
        key={name}
        name={name}
        type={type}
        placeholder={placeholder}
        value={form[name] || ""}
        onChange={updateForm}
        required={required}
      />
    );
  }

  function selectField(name, options) {
    return (
      <select
        key={name}
        name={name}
        value={form[name] || options[0]}
        onChange={updateForm}
      >
        {options.map((option) => (
          <option key={option} value={option}>{option}</option>
        ))}
      </select>
    );
  }

  function renderTable(title, columns, data, idField) {
    return (
      <div className="content-box">
        <h3>{title}</h3>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                {columns.map((column) => (
                  <th key={column}>{column.replaceAll("_", " ")}</th>
                ))}
              </tr>
            </thead>

            <tbody>
              {data.length > 0 ? data.map((item) => (
                <tr key={item[idField]}>
                  {columns.map((column) => (
                    <td key={column}>{item[column] ?? "-"}</td>
                  ))}
                </tr>
              )) : (
                <tr>
                  <td colSpan={columns.length}>No records found.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    );
  }

  function renderForm(title, key, fields, idField) {
    return (
      <div className="content-box">
        <h3>{title}</h3>

        <form
          className="patient-form"
          onSubmit={(event) => handleSubmit(event, key, idField)}
        >
          {fields}
          <button type="submit">Add Record</button>
        </form>
      </div>
    );
  }

  function renderPage() {
    switch (activePage) {
      case "Dashboard":
        return (
          <>
            <h2>Hospital Dashboard</h2>

            {loading && <p>Loading dashboard...</p>}

            <div className="dashboard-grid">
              {[
                ["Total Patients", patients.length],
                ["Total Doctors", doctors.length],
                ["Appointments", appointments.length],
                ["Total Bills", bills.length],
                ["Medicines", medicines.length]
              ].map(([title, count]) => (
                <div className="dashboard-card" key={title}>
                  <h3>{title}</h3>
                  <h1>{count}</h1>
                </div>
              ))}
            </div>
          </>
        );

      case "Patients":
        return (
          <>
            <h2>Patient Management</h2>

            {renderForm("Add Patient", "patients", [
              inputField("patient_id", "Patient ID", "number"),
              inputField("name", "Patient Name"),
              inputField("age", "Age", "number"),
              selectField("gender", ["Male", "Female", "Other"]),
              inputField("disease", "Disease")
            ], "patient_id")}

            {renderTable(
              "Patient Records",
              ["patient_id", "name", "age", "gender", "disease"],
              patients,
              "patient_id"
            )}
          </>
        );

      case "Doctors":
        return (
          <>
            <h2>Doctor Management</h2>

            {renderForm("Add Doctor", "doctors", [
              inputField("doctor_id", "Doctor ID", "number"),
              inputField("name", "Doctor Name"),
              inputField("specialization", "Specialization"),
              inputField("phone", "Phone Number"),
              inputField("experience", "Experience (Years)", "number")
            ], "doctor_id")}

            {renderTable(
              "Doctor Records",
              ["doctor_id", "name", "specialization", "phone", "experience"],
              doctors,
              "doctor_id"
            )}
          </>
        );

      case "Appointments":
        return (
          <>
            <h2>Appointment Management</h2>

            {renderForm("Book Appointment", "appointments", [
              inputField("appointment_id", "Appointment ID", "number"),
              inputField("patient_id", "Patient ID", "number"),
              inputField("doctor_id", "Doctor ID", "number"),
              inputField("date", "Appointment Date", "date"),
              inputField("time", "Appointment Time", "time"),
              selectField("status", ["Scheduled", "Booked", "Completed", "Cancelled"])
            ], "appointment_id")}

            {renderTable(
              "Appointment Records",
              ["appointment_id", "patient_id", "doctor_id", "date", "time", "status"],
              appointments,
              "appointment_id"
            )}
          </>
        );

      case "Billing":
        return (
          <>
            <h2>Billing Management</h2>

            {renderForm("Create Bill", "bills", [
              inputField("bill_id", "Bill ID", "number"),
              inputField("patient_id", "Patient ID", "number"),
              inputField("consultation_fee", "Consultation Fee", "number"),
              inputField("medicine_charges", "Medicine Charges", "number"),
              inputField("other_charges", "Other Charges", "number")
            ], "bill_id")}

            {renderTable(
              "Billing Records",
              ["bill_id", "patient_id", "consultation_fee",
               "medicine_charges", "other_charges", "total_amount"],
              bills,
              "bill_id"
            )}
          </>
        );

      case "Medicine Inventory":
        return (
          <>
            <h2>Medicine Inventory</h2>

            {renderForm("Add Medicine", "medicines", [
              inputField("medicine_id", "Medicine ID", "number"),
              inputField("name", "Medicine Name"),
              inputField("category", "Category"),
              inputField("quantity", "Quantity", "number"),
              inputField("price", "Price", "number"),
              inputField("expiry_date", "Expiry Date", "date")
            ], "medicine_id")}

            {renderTable(
              "Medicine Records",
              ["medicine_id", "name", "category", "quantity", "price", "expiry_date"],
              medicines,
              "medicine_id"
            )}
          </>
        );

      default:
        return <h2>Page not found</h2>;
    }
  }

  return (
    <div className="app-container">
      <aside className="sidebar">
        <h2>Hospital</h2>

        <nav>
          {menuItems.map((item) => (
            <button
              key={item}
              type="button"
              className={activePage === item ? "active" : ""}
              onClick={() => {
                setActivePage(item);
                setMessage("");
                setForm({});
              }}
            >
              {item}
            </button>
          ))}
        </nav>
      </aside>

      <main className="main-content">
        {message && (
          <p className={messageType}>{message}</p>
        )}

        {renderPage()}
      </main>
    </div>
  );
}

export default App;
