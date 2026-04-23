from database import connect

def add_doctor(name, specialization):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO doctors (name, specialization) VALUES (?, ?)",
        (name, specialization)
    )

    conn.commit()
    conn.close()
    print("Doctor added successfully!")


def view_doctors():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM doctors")
    rows = cursor.fetchall()

    if rows:
        print("\n--- Doctor List ---")
        for row in rows:
            print(f"ID: {row[0]} | Name: {row[1]} | Specialization: {row[2]}")
    else:
        print("No doctors found.")

    conn.close()


def update_doctor(id, name, specialization):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE doctors SET name=?, specialization=? WHERE id=?",
        (name, specialization, id)
    )

    conn.commit()
    conn.close()
    print("Doctor updated successfully!")


def delete_doctor(id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM doctors WHERE id=?", (id,))
    conn.commit()
    conn.close()

    print("Doctor deleted successfully!")