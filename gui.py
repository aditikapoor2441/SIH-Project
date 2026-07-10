import tkinter as tk
from tkinter import ttk, messagebox

from patient import PatientDetails

from validation import (
    validate_name,
    validate_age,
    validate_gender,
    validate_contact,
    validate_address
)

from database import (
    create_tables,
    insert_patient,
    exact_patient_exists,
    search_name,
    search_id,
    search_phone,
    get_all_patients,
    delete_patient,
    update_patient
)

from id_generator import generate_patient_id


# ==========================================
# Create Database
# ==========================================

create_tables()


# ==========================================
# Main Window
# ==========================================

root = tk.Tk()

root.title("Hospital Management System")

root.geometry("1200x700")

root.configure(bg="#ECECEC")

root.resizable(False, False)


# ==========================================
# Style
# ==========================================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    rowheight=28,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 11, "bold")
)


# ==========================================
# Sidebar
# ==========================================

sidebar = tk.Frame(
    root,
    bg="#1E3A5F",
    width=220
)

sidebar.pack(
    side="left",
    fill="y"
)


title = tk.Label(
    sidebar,
    text="🏥\nHospital\nManagement",
    bg="#1E3A5F",
    fg="white",
    font=("Arial", 18, "bold"),
    justify="center"
)

title.pack(
    pady=25
)


# ==========================================
# Main Area
# ==========================================

main_frame = tk.Frame(
    root,
    bg="white"
)

main_frame.pack(
    side="right",
    fill="both",
    expand=True
)


# ==========================================
# Frames
# ==========================================

register_frame = tk.Frame(main_frame, bg="white")

search_frame = tk.Frame(main_frame, bg="white")

patients_frame = tk.Frame(main_frame, bg="white")

stats_frame = tk.Frame(main_frame, bg="white")


# ==========================================
# Hide All Frames
# ==========================================

def hide_frames():

    register_frame.pack_forget()

    search_frame.pack_forget()

    patients_frame.pack_forget()

    stats_frame.pack_forget()


# ==========================================
# Show Register Page
# ==========================================

def show_register():

    hide_frames()

    register_frame.pack(
        fill="both",
        expand=True
    )


# ==========================================
# Show Search Page
# ==========================================

def show_search():

    hide_frames()

    search_frame.pack(
        fill="both",
        expand=True
    )


# ==========================================
# Show Patients Page
# ==========================================

def show_patients():

    hide_frames()

    patients_frame.pack(
        fill="both",
        expand=True
    )


# ==========================================
# Show Statistics Page
# ==========================================

def show_stats():

    hide_frames()

    stats_frame.pack(
        fill="both",
        expand=True
    )

# ==========================================
# Sidebar Buttons
# ==========================================

button_font = ("Arial", 12, "bold")

register_btn = tk.Button(
    sidebar,
    text="📝 Register Patient",
    font=button_font,
    bg="#4CAF50",
    fg="white",
    relief="flat",
    command=show_register
)
register_btn.pack(fill="x", padx=15, pady=8)

search_btn = tk.Button(
    sidebar,
    text="🔍 Search Patient",
    font=button_font,
    bg="#2196F3",
    fg="white",
    relief="flat",
    command=show_search
)
search_btn.pack(fill="x", padx=15, pady=8)

patients_btn = tk.Button(
    sidebar,
    text="📋 All Patients",
    font=button_font,
    bg="#FF9800",
    fg="white",
    relief="flat",
    command=show_patients
)
patients_btn.pack(fill="x", padx=15, pady=8)

stats_btn = tk.Button(
    sidebar,
    text="📊 Statistics",
    font=button_font,
    bg="#9C27B0",
    fg="white",
    relief="flat",
    command=show_stats
)
stats_btn.pack(fill="x", padx=15, pady=8)

exit_btn = tk.Button(
    sidebar,
    text="❌ Exit",
    font=button_font,
    bg="#F44336",
    fg="white",
    relief="flat",
    command=root.destroy
)
exit_btn.pack(fill="x", padx=15, pady=8)


# ==========================================
# REGISTER PAGE
# ==========================================

title = tk.Label(
    register_frame,
    text="Patient Registration",
    font=("Arial", 24, "bold"),
    bg="white"
)
title.pack(pady=20)


form = tk.Frame(register_frame, bg="white")
form.pack(pady=10)


# ---------------- Name ----------------

tk.Label(
    form,
    text="Full Name",
    font=("Arial", 12),
    bg="white"
).grid(row=0, column=0, sticky="w", pady=10)

name_entry = tk.Entry(form, width=40, font=("Arial", 11))
name_entry.grid(row=0, column=1)


# ---------------- Age ----------------

tk.Label(
    form,
    text="Age",
    font=("Arial", 12),
    bg="white"
).grid(row=1, column=0, sticky="w", pady=10)

age_entry = tk.Entry(form, width=40, font=("Arial", 11))
age_entry.grid(row=1, column=1)


# ---------------- Gender ----------------

tk.Label(
    form,
    text="Gender",
    font=("Arial", 12),
    bg="white"
).grid(row=2, column=0, sticky="w", pady=10)

gender_combo = ttk.Combobox(
    form,
    values=["Male", "Female"],
    state="readonly",
    width=37
)
gender_combo.grid(row=2, column=1)


# ---------------- Phone ----------------

tk.Label(
    form,
    text="Phone Number",
    font=("Arial", 12),
    bg="white"
).grid(row=3, column=0, sticky="w", pady=10)

contact_entry = tk.Entry(form, width=40, font=("Arial", 11))
contact_entry.grid(row=3, column=1)


# ---------------- Address ----------------

tk.Label(
    form,
    text="Address",
    font=("Arial", 12),
    bg="white"
).grid(row=4, column=0, sticky="w", pady=10)

address_entry = tk.Entry(form, width=40, font=("Arial", 11))
address_entry.grid(row=4, column=1)

# ==========================================
# Register Patient Logic
# ==========================================

def clear_form():
    """Clear all registration fields."""
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    gender_combo.set("")
    contact_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)


def register_patient():

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_combo.get().strip()
    contact = contact_entry.get().strip()
    address = address_entry.get().strip()

    # ---------------- Validation ----------------

    checks = [
        validate_name(name),
        validate_age(age),
        validate_gender(gender),
        validate_contact(contact),
        validate_address(address)
    ]

    for valid, message in checks:
        if not valid:
            messagebox.showerror(
                "Invalid Input",
                message
            )
            return

    # ---------------- Create Patient Object ----------------

    patient = PatientDetails(
        name=name,
        age=int(age),
        gender=gender,
        contact=contact,
        address=address
    )

    # ---------------- Duplicate Check ----------------

    existing = exact_patient_exists(patient)

    if existing:

        messagebox.showinfo(
            "Existing Patient",
            f"This patient already exists.\n\n"
            f"Patient ID:\n{existing[0]}"
        )

        return

    # ---------------- Generate Patient ID ----------------

    patient_id = generate_patient_id()

    # ---------------- Save ----------------

    insert_patient(
        patient_id,
        patient
    )

    messagebox.showinfo(
        "Registration Successful",
        f"Patient Registered Successfully!\n\n"
        f"Patient ID:\n\n{patient_id}"
    )

    clear_form()


# ==========================================
# Register Button
# ==========================================

register_button = tk.Button(
    register_frame,
    text="Register Patient",
    command=register_patient,
    font=("Arial", 13, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20,
    height=2,
    relief="flat",
    cursor="hand2"
)

register_button.pack(
    pady=25
)


# ==========================================
# Register Page Footer
# ==========================================

footer = tk.Label(
    register_frame,
    text="All patient information is stored securely in the hospital database.",
    bg="white",
    fg="gray40",
    font=("Arial", 10)
)

footer.pack(
    side="bottom",
    pady=20
)

# ==========================================
# SEARCH PAGE
# ==========================================

search_title = tk.Label(
    search_frame,
    text="Search Patient",
    font=("Arial", 24, "bold"),
    bg="white"
)

search_title.pack(pady=20)


search_box = tk.Frame(
    search_frame,
    bg="white"
)

search_box.pack(pady=10)


tk.Label(
    search_box,
    text="Search",
    bg="white",
    font=("Arial",12)
).grid(row=0,column=0,padx=10)


search_entry = tk.Entry(
    search_box,
    width=40,
    font=("Arial",11)
)

search_entry.grid(row=0,column=1,padx=10)


search_type = ttk.Combobox(
    search_box,
    values=[
        "Patient ID",
        "Name",
        "Phone"
    ],
    state="readonly",
    width=15
)

search_type.current(0)

search_type.grid(row=0,column=2,padx=10)


results = tk.Text(
    search_frame,
    width=90,
    height=20,
    font=("Consolas",11)
)

results.pack(pady=20)


def search_patient():

    results.delete(
        "1.0",
        tk.END
    )

    value = search_entry.get().strip()

    if value == "":
        messagebox.showerror(
            "Error",
            "Please enter something to search."
        )
        return

    option = search_type.get()

    if option == "Patient ID":

        patient = search_id(value)

        if not patient:

            results.insert(
                tk.END,
                "No patient found."
            )

            return

        patients = [patient]

    elif option == "Phone":

        patient = search_phone(value)

        if not patient:

            results.insert(
                tk.END,
                "No patient found."
            )

            return

        patients = [patient]

    else:

        patients = search_name(value)

        if len(patients)==0:

            results.insert(
                tk.END,
                "No patients found."
            )

            return
    for patient in patients:

        results.insert(
            tk.END,
            f"""
========================================

Database ID : {patient[0]}

Patient ID  : {patient[1]}

Name        : {patient[2]}

Age         : {patient[3]}

Gender      : {patient[4]}

Phone       : {patient[5]}

Address     : {patient[6]}

========================================

"""
        )


search_button = tk.Button(

    search_frame,

    text="Search",

    command=search_patient,

    bg="#2196F3",

    fg="white",

    font=("Arial",12,"bold"),

    width=15

)

search_button.pack()

# ==========================================
# ALL PATIENTS PAGE
# ==========================================

patients_title = tk.Label(
    patients_frame,
    text="All Registered Patients",
    font=("Arial", 24, "bold"),
    bg="white"
)

patients_title.pack(pady=20)


table_frame = tk.Frame(
    patients_frame,
    bg="white"
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


scrollbar = ttk.Scrollbar(table_frame)

scrollbar.pack(
    side="right",
    fill="y"
)


patient_table = ttk.Treeview(
    table_frame,
    yscrollcommand=scrollbar.set,
    columns=(
        "Patient ID",
        "Name",
        "Age",
        "Gender",
        "Phone",
        "Address"
    ),
    show="headings"
)

scrollbar.config(command=patient_table.yview)


# -----------------------
# Headings
# -----------------------

patient_table.heading("Patient ID", text="Patient ID")
patient_table.heading("Name", text="Name")
patient_table.heading("Age", text="Age")
patient_table.heading("Gender", text="Gender")
patient_table.heading("Phone", text="Phone")
patient_table.heading("Address", text="Address")


patient_table.column("Patient ID", width=150)
patient_table.column("Name", width=180)
patient_table.column("Age", width=60, anchor="center")
patient_table.column("Gender", width=80, anchor="center")
patient_table.column("Phone", width=130)
patient_table.column("Address", width=250)


patient_table.pack(
    fill="both",
    expand=True
)


# ==========================================
# Load Patients
# ==========================================

def load_patients():

    for row in patient_table.get_children():
        patient_table.delete(row)

    patients = get_all_patients()

    for patient in patients:

        patient_table.insert(
            "",
            "end",
            values=(
                patient[1],   # Patient ID
                patient[2],   # Name
                patient[3],   # Age
                patient[4],   # Gender
                patient[5],   # Phone
                patient[6]    # Address
            )
        )


# ==========================================
# Refresh Button
# ==========================================

refresh_button = tk.Button(
    patients_frame,
    text="Refresh Table",
    command=load_patients,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 12, "bold"),
    width=18
)

refresh_button.pack(
    pady=10
)


# ==========================================
# Double Click Patient
# ==========================================

def show_selected_patient(event):

    selected = patient_table.focus()

    if not selected:
        return

    values = patient_table.item(selected)["values"]

    messagebox.showinfo(
        "Patient Details",

        f"""
Patient ID : {values[0]}

Name       : {values[1]}

Age        : {values[2]}

Gender     : {values[3]}

Phone      : {values[4]}

Address    : {values[5]}
"""
    )


patient_table.bind(
    "<Double-1>",
    show_selected_patient
)


# ==========================================
# Update Table Every Time Page Opens
# ==========================================

def show_patients():

    hide_frames()

    load_patients()

    patients_frame.pack(
        fill="both",
        expand=True
    )

# ==========================================
# Statistics Page
# ==========================================

stats_title = tk.Label(
    stats_frame,
    text="Hospital Statistics",
    font=("Arial", 24, "bold"),
    bg="white"
)

stats_title.pack(pady=20)


stats_label = tk.Label(
    stats_frame,
    text="",
    font=("Arial",16),
    bg="white",
    justify="left"
)

stats_label.pack(pady=30)


def update_statistics():

    total = len(get_all_patients())

    stats_label.config(
        text=f"""

Total Registered Patients : {total}

Database Status : Connected

Hospital System : Running

"""
    )


def show_stats():

    hide_frames()

    update_statistics()

    stats_frame.pack(
        fill="both",
        expand=True
    )


# ==========================================
# Delete Selected Patient
# ==========================================

def delete_selected():

    selected = patient_table.focus()

    if not selected:

        messagebox.showerror(
            "Error",
            "Please select a patient."
        )

        return

    values = patient_table.item(selected)["values"]

    answer = messagebox.askyesno(
        "Delete",
        f"Delete patient {values[1]}?"
    )

    if not answer:
        return

    delete_patient(values[0])

    load_patients()

    messagebox.showinfo(
        "Deleted",
        "Patient deleted successfully."
    )


delete_button = tk.Button(

    patients_frame,

    text="Delete Selected",

    bg="#F44336",

    fg="white",

    font=("Arial",12,"bold"),

    command=delete_selected

)

delete_button.pack(
    pady=10
)


# ==========================================
# Status Bar
# ==========================================

status = tk.Label(

    root,

    text="Hospital Management System Ready",

    bd=1,

    relief=tk.SUNKEN,

    anchor="w",

    bg="#DDDDDD"

)

status.pack(
    side="bottom",
    fill="x"
)


# ==========================================
# Default Page
# ==========================================

show_register()


# ==========================================
# Start Program
# ==========================================

root.mainloop()