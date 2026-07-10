import datetime
from database import get_last_patient_id


def generate_patient_id():

    year = datetime.datetime.now().year

    last = get_last_patient_id(year)

    if last:

        number = int(last[0].split("-")[2]) + 1

    else:

        number = 1

    return f"PAT-{year}-{number:05d}"