from datetime import datetime


def generate_patient_id(insert_id):
    year = datetime.now().year
    return f"PAT-{year}-{insert_id:05d}"
