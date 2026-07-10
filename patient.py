from dataclasses import dataclass

@dataclass
class PatientDetails:
    name: str
    age: int
    gender: str
    contact: str
    address: str