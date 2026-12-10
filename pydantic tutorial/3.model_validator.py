from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Annotated
class patient(BaseModel):
    name: str  
    age: int 
    Email: EmailStr
    weight: float
    married: bool
    allergies: List[str]  
    contact_details: Dict[str, str]  

    @model_validator(mode='after')
    def validator_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Emergency contact required for patients older than 60')
        return model
    
def insert_patient_data(patient: patient):       # TO INSERT THE DATA

    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Weight: {patient.weight}")
    print(f"Married: {patient.married}")
    print(f"Allergies: {patient.allergies}")
    print(f"Contact Details: {patient.contact_details}")
    print("Inserted into databse")

def update_patient_data(patient: patient):      # TO UPDATE THE DATA
    print(f"Name: {patient.name}")
    print(f"Age: {patient.age}")
    print(f"Weight: {patient.weight}")
    print(f"Married: {patient.married}")
    print(f"Allergies: {patient.allergies}")
    print(f"Contact Details: {patient.contact_details}")
    print("Data updated")

patient_info = {'name': 'Rahul Sooryavanshi','age': 70, 'Email': 'rahul.work32@sbi.com', 'weight': 75.3, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'location': 'Bangalore', 'ph no': '9846538445', 'emergency': '9846538446'}}
patient2 = patient(**patient_info)
insert_patient_data(patient2)
# update_patient_data(patient2)