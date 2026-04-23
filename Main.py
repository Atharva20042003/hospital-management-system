from database import connect
from patient import addpatient, view_patients, update_patient, delete_patient
from doctors import add_doctor, view_doctors, update_doctor, delete_doctor
from appointment import add_appointment, view_appointments


# ===== DATABASE SETUP =====
conn = connect()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patient (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialization TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    date TEXT,
    FOREIGN KEY(patient_id) REFERENCES patient(id),
    FOREIGN KEY(doctor_id) REFERENCES doctors(id)
)
""")

conn.commit()
conn.close()


# ===== MENU =====
while True:

    print("\n====== Hospital Management System ======")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Update Patient")
    print("4. Delete Patient")
    print("5. Add Doctor")
    print("6. View Doctors")
    print("7. Update Doctor")
    print("8. Delete Doctor")
    print("9. Add Appointment")
    print("10. View Appointments")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter patient name: ")

        try:
            age = int(input("Enter patient age: "))
        except ValueError:
            print("❌ Invalid age!")
            continue

        gender = input("Enter patient gender: ")
        addpatient(name, age, gender)

    elif choice == "2":
        view_patients()

    elif choice == "3":
        try:
            id = int(input("Enter patient ID: "))
        except ValueError:
            print("❌ Invalid ID!")
            continue

        name = input("Enter new name: ")

        try:
            age = int(input("Enter new age: "))
        except ValueError:
            print("❌ Invalid age!")
            continue

        gender = input("Enter new gender: ")
        update_patient(id, name, age, gender)

    elif choice == "4":
        try:
            id = int(input("Enter patient ID: "))
        except ValueError:
            print("❌ Invalid ID!")
            continue

        delete_patient(id)

    elif choice == "5":
        name = input("Enter doctor name: ")
        specialization = input("Enter specialization: ")
        add_doctor(name, specialization)

    elif choice == "6":
        view_doctors()

    elif choice == "7":
        try:
            id = int(input("Enter doctor ID: "))
        except ValueError:
            print("❌ Invalid ID!")
            continue

        name = input("Enter new name: ")
        specialization = input("Enter new specialization: ")
        update_doctor(id, name, specialization)

    elif choice == "8":
        try:
            id = int(input("Enter doctor ID: "))
        except ValueError:
            print("❌ Invalid ID!")
            continue

        delete_doctor(id)

    elif choice == "9":
        try:
            patient_id = int(input("Enter Patient ID: "))
            doctor_id = int(input("Enter Doctor ID: "))
        except ValueError:
            print("❌ IDs must be numbers!")
            continue

        date = input("Enter Date (YYYY-MM-DD): ")
        add_appointment(patient_id, doctor_id, date)

    elif choice == "10":
        view_appointments()

    elif choice == "11":
        print("Exiting system...")
        break

    else:
        print("❌ Invalid choice!")