from database import connect

def add_appointment(patient_id, doctor_id, date):
    conn = connect()
    cursor = conn.cursor()

    # Check patient exists
    cursor.execute("SELECT * FROM patient WHERE id=?", (patient_id,))
    if not cursor.fetchone():
        print("❌ Patient not found!")
        conn.close()
        return

    # Check doctor exists
    cursor.execute("SELECT * FROM doctors WHERE id=?", (doctor_id,))
    if not cursor.fetchone():
        print("❌ Doctor not found!")
        conn.close()
        return

    cursor.execute(
        "INSERT INTO appointments (patient_id, doctor_id, date) VALUES (?, ?, ?)",
        (patient_id, doctor_id, date)
    )

    conn.commit()
    conn.close()
    print("✅ Appointment added successfully!")


def view_appointments():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT appointments.id, patient.name, doctors.name, appointments.date
    FROM appointments
    JOIN patient ON appointments.patient_id = patient.id
    JOIN doctors ON appointments.doctor_id = doctors.id
    """)

    rows = cursor.fetchall()

    if rows:
        print("\n--- Appointment List ---")
        for row in rows:
            print(f"ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Date: {row[3]}")
    else:
        print("No appointments found.")

    conn.close()