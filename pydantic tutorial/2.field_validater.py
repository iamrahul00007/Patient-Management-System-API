from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Annotated
class patient(BaseModel):
    name: str  
    age: int 
    Email: EmailStr
    weight: float
    married: bool
    allergies: List[str]  
    contact_details: Dict[str, str]  

    @field_validator('Email', mode = "after")
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com', 'sbi.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of the following: {', '.join(valid_domains)}")
        return value
    
    @field_validator('name', mode = "after")
    @classmethod
    def name_validator(cls, value):
        return value.upper()
    
    @field_validator('age', mode = "before")
    @classmethod
    def age_validator(cls, value):
        if 0<value<100:
            return value
        else:
            raise ValueError("Please enter a valid age between 0 and 100")
        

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


patient_info = {'name': 'Rahul','age': 30, 'Email': 'rahul.work32@sbi.com', 'weight': 75.3, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'location': 'Bangalore', 'ph no': '9846538445'}}
patient2 = patient(**patient_info)
insert_patient_data(patient2)
# update_patient_data(patient2)