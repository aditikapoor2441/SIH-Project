import sqlite3

DATABASE = "hospital.db"


def connect():
    return sqlite3.connect(DATABASE)


def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id TEXT UNIQUE,
        name TEXT,
        age INTEGER,
        gender TEXT,
        contact TEXT,
        address TEXT
    )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# Insert Patient
# -----------------------------
def insert_patient(patient_id, patient):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO patients
    (patient_id,name,age,gender,contact,address)

    VALUES (?,?,?,?,?,?)
    """, (
        patient_id,
        patient.name,
        patient.age,
        patient.gender,
        patient.contact,
        patient.address
    ))

    conn.commit()
    conn.close()


# -----------------------------
# Find Exact Duplicate
# -----------------------------
def exact_patient_exists(patient):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT patient_id
    FROM patients

    WHERE
    name=?
    AND age=?
    AND gender=?
    AND contact=?
    AND address=?
    """, (

        patient.name,
        patient.age,
        patient.gender,
        patient.contact,
        patient.address

    ))

    result = cursor.fetchone()

    conn.close()

    return result


# -----------------------------
# Get Last Patient ID
# -----------------------------
def get_last_patient_id(year):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT patient_id

    FROM patients

    WHERE patient_id LIKE ?

    ORDER BY patient_id DESC

    LIMIT 1
    """, (f"PAT-{year}-%",))

    result = cursor.fetchone()

    conn.close()

    return result


# -----------------------------
# Search by Name
# -----------------------------
def search_name(name):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM patients
    WHERE name LIKE ?
    """, (f"%{name}%",))

    results = cursor.fetchall()

    conn.close()

    return results


# -----------------------------
# Search by Patient ID
# -----------------------------
def search_id(patient_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM patients
    WHERE patient_id=?
    """, (patient_id,))

    result = cursor.fetchone()

    conn.close()

    return result


# -----------------------------
# Get All Patients
# -----------------------------
def get_all_patients():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM patients
    ORDER BY id DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results

# -----------------------------
# Search by Phone
# -----------------------------
def search_phone(contact):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM patients
    WHERE contact=?
    """, (contact,))

    result = cursor.fetchone()

    conn.close()

    return result

# -----------------------------
# Delete Patient
# -----------------------------
def delete_patient(patient_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM patients
    WHERE patient_id=?
    """, (patient_id,))

    conn.commit()
    conn.close()


# -----------------------------
# Update Patient
# -----------------------------
def update_patient(patient_id, patient):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients

    SET
        name=?,
        age=?,
        gender=?,
        contact=?,
        address=?

    WHERE patient_id=?
    """, (

        patient.name,
        patient.age,
        patient.gender,
        patient.contact,
        patient.address,
        patient_id

    ))

    conn.commit()
    conn.close()