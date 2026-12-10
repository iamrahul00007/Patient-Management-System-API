from pydantic import BaseModel, EmailStr, AnyUrl, Field, computed_field
from typing import List, Dict, Annotated
class patient(BaseModel):
    name: str  
    age: int 
    Email: EmailStr
    height: float
    weight: float
    married: bool
    allergies: List[str]  
    contact_details: Dict[str, str]  

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/ ((self.height/100)**2), 2)
        return bmi

def insert_patient_data(patient: patient):       # TO INSERT THE DATA

    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Height: {patient.height}")
    print(f"Weight: {patient.weight}")
    print(f"BMI: {patient.bmi}")
    print(f"Married: {patient.married}")
    print(f"Allergies: {patient.allergies}")
    print(f"Contact Details: {patient.contact_details}")

    print("Inserted into databse")

def update_patient_data(patient: patient):      # TO UPDATE THE DATA

    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Height: {patient.height}")
    print(f"Weight: {patient.weight}")
    print(f"BMI: {patient.bmi}")
    print(f"Married: {patient.married}")
    print(f"Allergies: {patient.allergies}")
    print(f"Contact Details: {patient.contact_details}")

    print("Data updated")

patient_info = {'name': 'Rahul Sooryavanshi','age': 70, 'Email': 'rahul.work32@sbi.com', 'height': 175.0, 'weight': 75.3, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'location': 'Bangalore', 'ph no': '9846538445', 'emergency': '9846538446'}}

patient2 = patient(**patient_info)

insert_patient_data(patient2)
# update_patient_data(patient2)