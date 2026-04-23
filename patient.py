from database import connect

def addpatient(name, age, gender):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO patient (name, age, gender) VALUES (?, ?, ?)",
        (name, age, gender)
    )

    conn.commit()
    conn.close()
    print("Patient added successfully!")


def view_patients():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patient")
    rows = cursor.fetchall()

    if rows:
        print("\n--- Patient List ---")
        for row in rows:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Gender: {row[3]}")
    else:
        print("No patients found.")

    conn.close()


def update_patient(id, name, age, gender):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE patient SET name=?, age=?, gender=? WHERE id=?",
        (name, age, gender, id)
    )

    conn.commit()
    conn.close()
    print("Patient updated successfully!")


def delete_patient(id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patient WHERE id=?", (id,))
    conn.commit()
    conn.close()

    print("Patient deleted successfully!")