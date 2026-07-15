import tkinter as tk
from tkinter import ttk, messagebox
import requests

from patient import PatientDetails

from validation import (
    validate_name,
    validate_age,
    validate_gender,
    validate_contact,
    validate_address
)

from id_generator import generate_patient_id


# ============================================
# API CONFIG
# ============================================

API_URL = "http://127.0.0.1:8001"


# ============================================
# WINDOW
# ============================================

root = tk.Tk()

root.title("QueueCare Hospital Management")

root.geometry("1200x700")

root.configure(bg="#ECECEC")

root.resizable(False, False)


# ============================================
# STYLE
# ============================================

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


# ============================================
# SIDEBAR
# ============================================

sidebar = tk.Frame(
    root,
    width=220,
    bg="#0F4C81"
)

sidebar.pack(
    side="left",
    fill="y"
)


title = tk.Label(
    sidebar,
    text="🏥\nQueueCare",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#0F4C81",
    justify="center"
)

title.pack(
    pady=25
)


# ============================================
# MAIN AREA
# ============================================

main_frame = tk.Frame(
    root,
    bg="white"
)

main_frame.pack(
    side="right",
    fill="both",
    expand=True
)


register_frame = tk.Frame(main_frame, bg="white")

search_frame = tk.Frame(main_frame, bg="white")

patients_frame = tk.Frame(main_frame, bg="white")

stats_frame = tk.Frame(main_frame, bg="white")


# ============================================
# HIDE ALL PAGES
# ============================================

def hide_frames():

    register_frame.pack_forget()

    search_frame.pack_forget()

    patients_frame.pack_forget()

    stats_frame.pack_forget()


# ============================================
# SHOW PAGES
# ============================================

def show_register():

    hide_frames()

    register_frame.pack(
        fill="both",
        expand=True
    )


def show_search():

    hide_frames()

    search_frame.pack(
        fill="both",
        expand=True
    )


def show_patients():

    hide_frames()

    patients_frame.pack(
        fill="both",
        expand=True
    )


def show_stats():

    hide_frames()

    stats_frame.pack(
        fill="both",
        expand=True
    )

# ============================================
# SIDEBAR BUTTONS
# ============================================

button_font = ("Arial", 12, "bold")

tk.Button(
    sidebar,
    text="📝 Register",
    font=button_font,
    bg="#2E8B57",
    fg="white",
    relief="flat",
    command=show_register
).pack(fill="x", padx=15, pady=8)

tk.Button(
    sidebar,
    text="🔍 Search",
    font=button_font,
    bg="#1976D2",
    fg="white",
    relief="flat",
    command=show_search
).pack(fill="x", padx=15, pady=8)

tk.Button(
    sidebar,
    text="📋 Patients",
    font=button_font,
    bg="#F57C00",
    fg="white",
    relief="flat",
    command=show_patients
).pack(fill="x", padx=15, pady=8)

tk.Button(
    sidebar,
    text="📊 Statistics",
    font=button_font,
    bg="#8E24AA",
    fg="white",
    relief="flat",
    command=show_stats
).pack(fill="x", padx=15, pady=8)

tk.Button(
    sidebar,
    text="❌ Exit",
    font=button_font,
    bg="#D32F2F",
    fg="white",
    relief="flat",
    command=root.destroy
).pack(fill="x", padx=15, pady=8)


# ============================================
# REGISTER PAGE
# ============================================

heading = tk.Label(
    register_frame,
    text="Patient Registration",
    font=("Arial", 24, "bold"),
    bg="white"
)

heading.pack(pady=20)


form = tk.Frame(
    register_frame,
    bg="white"
)

form.pack(pady=15)


# --------------------------------------------
# Full Name
# --------------------------------------------

tk.Label(
    form,
    text="Full Name",
    bg="white",
    font=("Arial", 12)
).grid(row=0, column=0, sticky="w", pady=10)

name_entry = tk.Entry(
    form,
    width=40,
    font=("Arial", 11)
)

name_entry.grid(row=0, column=1, padx=15)


# --------------------------------------------
# Age
# --------------------------------------------

tk.Label(
    form,
    text="Age",
    bg="white",
    font=("Arial", 12)
).grid(row=1, column=0, sticky="w", pady=10)

age_entry = tk.Entry(
    form,
    width=40,
    font=("Arial", 11)
)

age_entry.grid(row=1, column=1, padx=15)


# --------------------------------------------
# Gender
# --------------------------------------------

tk.Label(
    form,
    text="Gender",
    bg="white",
    font=("Arial", 12)
).grid(row=2, column=0, sticky="w", pady=10)

gender_combo = ttk.Combobox(
    form,
    values=["Male", "Female"],
    width=37,
    state="readonly"
)

gender_combo.grid(row=2, column=1, padx=15)


# --------------------------------------------
# Contact Number
# --------------------------------------------

tk.Label(
    form,
    text="Phone Number",
    bg="white",
    font=("Arial", 12)
).grid(row=3, column=0, sticky="w", pady=10)

contact_entry = tk.Entry(
    form,
    width=40,
    font=("Arial", 11)
)

contact_entry.grid(row=3, column=1, padx=15)


# --------------------------------------------
# Address
# --------------------------------------------

tk.Label(
    form,
    text="Address",
    bg="white",
    font=("Arial", 12)
).grid(row=4, column=0, sticky="w", pady=10)

address_entry = tk.Entry(
    form,
    width=40,
    font=("Arial", 11)
)

address_entry.grid(row=4, column=1, padx=15)


# --------------------------------------------
# Reason for Visit
# --------------------------------------------

tk.Label(
    form,
    text="Reason for Visit",
    bg="white",
    font=("Arial", 12)
).grid(row=5, column=0, sticky="w", pady=10)

reason_entry = tk.Entry(
    form,
    width=40,
    font=("Arial", 11)
)

reason_entry.grid(row=5, column=1, padx=15)

# ============================================
# REGISTER PATIENT
# ============================================

def clear_form():

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    gender_combo.set("")
    contact_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    reason_entry.delete(0, tk.END)


def register_patient():

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_combo.get().strip()
    contact = contact_entry.get().strip()
    address = address_entry.get().strip()
    reason = reason_entry.get().strip()

    validators = [

        validate_name(name),

        validate_age(age),

        validate_gender(gender),

        validate_contact(contact),

        validate_address(address)

    ]

    for valid, msg in validators:

        if not valid:

            messagebox.showerror(
                "Invalid Input",
                msg
            )

            return

    payload = {

        "name": name,

        "age": int(age),

        "gender": gender,

        "contact": contact,

        "address": address,

        "reason_for_visit": reason

    }

    try:

        response = requests.post(

            f"{API_URL}/save-patient",

            json=payload,

            timeout=10

        )

    except requests.exceptions.ConnectionError:

        messagebox.showerror(

            "Connection Error",

            "Could not connect to QueueCare API."

        )

        return

    except Exception as e:

        messagebox.showerror(

            "Error",

            str(e)

        )

        return

    if response.status_code != 200:

        messagebox.showerror(

            "Server Error",

            response.text

        )

        return

    result = response.json()
    print("POST Response:", result)

        # =====================================
    # RETURNING PATIENT
    # =====================================

    if result["status"] == "returning_patient":

        messagebox.showinfo(

            "Returning Patient",

            f"""Patient already exists.

            Patient ID:
            {result['patient_id']}

            Welcome back
            {result['name']}"""

        )

        clear_form()

        return


    # =====================================
    # NEW PATIENT
    # =====================================

    insert_id = result["insert_id"]

    patient_id = generate_patient_id(insert_id)

    insert_id = result["insert_id"]

    print("Insert ID:", insert_id)
    print("Generated Patient ID:", patient_id)

    update = requests.put(
    f"{API_URL}/update-patient-id/{insert_id}",
    params={
        "patient_id": patient_id
    }
)

    print("PUT Status:", update.status_code)
    print("PUT Response:", update.text)

    if update.status_code != 200:

        messagebox.showerror(

            "Error",

            "Could not update Patient ID."

        )

        return

    messagebox.showinfo(

        "Success",

        f"""Patient Registered Successfully!

Patient ID

{patient_id}"""

    )

    clear_form()


# ============================================
# REGISTER BUTTON
# ============================================

register_button = tk.Button(

    register_frame,

    text="Register Patient",

    command=register_patient,

    bg="#2E8B57",

    fg="white",

    font=("Arial",13,"bold"),

    width=22,

    height=2

)

register_button.pack(
    pady=30
)

# ============================================
# SEARCH PAGE
# ============================================

search_heading = tk.Label(
    search_frame,
    text="Search Patient",
    font=("Arial", 24, "bold"),
    bg="white"
)

search_heading.pack(pady=20)


search_form = tk.Frame(
    search_frame,
    bg="white"
)

search_form.pack(pady=20)


tk.Label(
    search_form,
    text="Search By",
    font=("Arial",12),
    bg="white"
).grid(row=0,column=0,padx=10)


search_option = ttk.Combobox(

    search_form,

    values=[

        "Patient ID",

        "Phone Number"

    ],

    state="readonly",

    width=18

)

search_option.current(0)

search_option.grid(row=0,column=1,padx=10)


search_entry = tk.Entry(

    search_form,

    width=35,

    font=("Arial",11)

)

search_entry.grid(row=0,column=2,padx=10)


result_box = tk.Text(

    search_frame,

    width=80,

    height=18,

    font=("Consolas",11)

)

result_box.pack(
    pady=20
)

# ============================================
# SEARCH FUNCTION
# ============================================

def search_patient():

    result_box.delete(
        "1.0",
        tk.END
    )

    value = search_entry.get().strip()

    if value == "":

        messagebox.showerror(

            "Error",

            "Enter something to search."

        )

        return

    option = search_option.get()

    try:

        if option == "Patient ID":

            response = requests.get(

                f"{API_URL}/get-patient/{value}"

            )

            if response.status_code != 200:

                raise Exception("Server Error")

            data = response.json()

            if data["status"] == "error":

                result_box.insert(

                    tk.END,

                    "Patient not found."

                )

                return

            patient = data["patient"]

            result_box.insert(

                tk.END,

f"""Patient ID : {patient['patient_id']}

Name       : {patient['name']}

Age        : {patient['age']}

Gender     : {patient['gender']}

Phone      : {patient['contact']}
"""

            )

        else:

            response = requests.get(

                f"{API_URL}/check-patient/{value}"

            )

            if response.status_code != 200:

                raise Exception("Server Error")

            data = response.json()

            if data["status"] == "not_found":

                result_box.insert(

                    tk.END,

                    "Patient not found."

                )

                return

            result_box.insert(

                tk.END,

f"""Name

Age

Gender

Contact

Address

{data['patient_id']}
"""

            )

    except Exception as e:

        messagebox.showerror(

            "Error",

            str(e)

        )


search_button = tk.Button(

    search_frame,

    text="Search",

    command=search_patient,

    bg="#1976D2",

    fg="white",

    font=("Arial",12,"bold"),

    width=18

)

search_button.pack()

# ============================================
# ALL PATIENTS PAGE
# ============================================

patients_heading = tk.Label(
    patients_frame,
    text="All Registered Patients",
    font=("Arial",24,"bold"),
    bg="white"
)

patients_heading.pack(pady=20)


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

    columns=(

        "Patient ID",
        "Name",
        "Age",
        "Gender",
        "Contact",
        "Address"

    ),

    show="headings",

    yscrollcommand=scrollbar.set

)

scrollbar.config(
    command=patient_table.yview
)


patient_table.heading(
    "Patient ID",
    text="Patient ID"
)

patient_table.heading(
    "Name",
    text="Name"
)

patient_table.heading(
    "Age",
    text="Age"
)

patient_table.heading(
    "Gender",
    text="Gender"
)

patient_table.heading(
    "Contact",
    text="Phone"
)

patient_table.heading(
    "Address",
    text="Address"
)


patient_table.column(
    "Patient ID",
    width=150
)

patient_table.column(
    "Name",
    width=180
)

patient_table.column(
    "Age",
    width=70,
    anchor="center"
)

patient_table.column(
    "Gender",
    width=90,
    anchor="center"
)

patient_table.column(
    "Contact",
    width=140
)

patient_table.column(
    "Address",
    width=260
)


patient_table.pack(
    fill="both",
    expand=True
)

# ============================================
# LOAD ALL PATIENTS FROM API
# ============================================

def load_patients():

    for row in patient_table.get_children():

        patient_table.delete(row)

    try:

        response = requests.get(

            f"{API_URL}/all-patients"

        )

    except Exception as e:

        messagebox.showerror(

            "Connection Error",

            str(e)

        )

        return

    if response.status_code != 200:

        messagebox.showerror(

            "Error",

            response.text

        )

        return

    data = response.json()

    if data["status"] != "success":

        return

    for patient in data["patients"]:

        patient_table.insert(

            "",

            tk.END,

            values=(

                patient["patient_id"],

                patient["name"],

                patient["age"],

                patient["gender"],

                patient["contact"],

                patient["address"]

            )

        )

        # ============================================
# REFRESH TABLE
# ============================================

refresh_button = tk.Button(

    patients_frame,

    text="Refresh",

    command=load_patients,

    bg="#2E8B57",

    fg="white",

    font=("Arial",12,"bold"),

    width=18

)

refresh_button.pack(
    pady=10
)


# ============================================
# SHOW PATIENTS PAGE
# ============================================

def show_patients():

    hide_frames()

    load_patients()

    patients_frame.pack(

        fill="both",

        expand=True

    )

    # ============================================
# SHOW COMPLETE PATIENT DETAILS
# ============================================

def show_patient_details(event):

    selected = patient_table.focus()

    if not selected:
        return

    values = patient_table.item(selected)["values"]

    patient_id = values[0]

    try:

        response = requests.get(
            f"{API_URL}/get-patient/{patient_id}"
        )

    except Exception as e:

        messagebox.showerror(
            "Connection Error",
            str(e)
        )

        return

    if response.status_code != 200:

        messagebox.showerror(
            "Error",
            response.text
        )

        return

    data = response.json()

    if data["status"] != "success":

        messagebox.showerror(
            "Error",
            "Patient not found."
        )

        return

    patient = data["patient"]

    history = ""

    for visit in patient["visit_history"]:

        history += (
            f"Visit {visit['visit_number']}\n"
            f"Reason : {visit['reason_for_visit']}\n"
            f"Date   : {visit['visited_at']}\n\n"
        )

    if history == "":
        history = "No Visit History"

    messagebox.showinfo(

        "Patient Details",

f"""
Patient ID : {patient['patient_id']}

Name : {patient['name']}

Age : {patient['age']}

Gender : {patient['gender']}

Phone : {patient['contact']}

Address : {patient['address']}

Total Visits : {patient['total_visits']}

----------------------------

Visit History

{history}
"""
    )


patient_table.bind(
    "<Double-1>",
    show_patient_details)

# ============================================
# DELETE PATIENT
# ============================================

def delete_selected_patient():

    selected = patient_table.focus()

    if not selected:

        messagebox.showerror(

            "Error",

            "Please select a patient."

        )

        return

    values = patient_table.item(selected)["values"]

    patient_id = values[0]

    answer = messagebox.askyesno(

        "Delete Patient",

        f"Delete Patient\n\n{patient_id} ?"

    )

    if not answer:

        return

    response = requests.delete(

        f"{API_URL}/delete-patient/{patient_id}"

    )

    if response.status_code != 200:

        messagebox.showerror(

            "Error",

            response.text

        )

        return

    load_patients()

    messagebox.showinfo(

        "Success",

        "Patient Deleted Successfully."

    )


delete_button = tk.Button(

    patients_frame,

    text="Delete Selected",

    bg="#D32F2F",

    fg="white",

    font=("Arial",12,"bold"),

    width=18,

    command=delete_selected_patient

)

delete_button.pack(
    pady=10
)

# ============================================
# STATISTICS PAGE
# ============================================

stats_heading = tk.Label(

    stats_frame,

    text="Hospital Statistics",

    bg="white",

    font=("Arial",24,"bold")

)

stats_heading.pack(
    pady=25
)


stats_label = tk.Label(

    stats_frame,

    bg="white",

    font=("Arial",16),

    justify="left"

)

stats_label.pack(
    pady=30
)


def update_statistics():

    response = requests.get(

        f"{API_URL}/all-patients"

    )

    if response.status_code != 200:

        return

    data = response.json()

    total = len(data["patients"])

    stats_label.config(

        text=f"""

Total Registered Patients

{total}

Database Status

Connected

QueueCare API

Online

"""

    )


def show_stats():

    hide_frames()

    update_statistics()

    stats_frame.pack(

        fill="both",

        expand=True

    )

    # ============================================
# STATUS BAR
# ============================================

status = tk.Label(

    root,

    text="QueueCare Hospital Management System",

    bd=1,

    relief=tk.SUNKEN,

    anchor="w"

)

status.pack(

    side="bottom",

    fill="x"

)


# ============================================
# START PAGE
# ============================================

show_register()


# ============================================
# START APPLICATION
# ============================================

root.mainloop()
