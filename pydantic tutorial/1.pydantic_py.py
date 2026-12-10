# def insert_patient_data(name: str, age: int):       # TO INSERT THE DATA

#     if type(name)== str and type(age)== int:
#         if age < 0:
#             raise ValueError("Age can not be negative in nature")
#         print(name)
#         print(age)
#         print("Inserted into databse")
    
#     else:
#         raise TypeError("Incorrect data type")
    
# def update_patient_data(name: str, age: int):       # TO UPDATE THE DATA

#     if type(name)== str and type(age)== int:
#         if age < 0:
#             raise ValueError("Age can not be negative in nature")
#         print(name)
#         print(age)
#         print("Data is updated")
    
#     else:
#         raise TypeError("Incorrect data type")
    
# insert_patient_data("Rahul", 45)

# #-----------------To avoid these kind of mannual code, pydantic comes forward to build a husle free coding environment-----------------------------------------------------------
from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Annotated
class patient(BaseModel):
    name: str = Annotated[str, Field(..., min_length=2, max_length=50, title="Patient Name", description="The name of the patient")]  

    age: int = Annotated[int, Field(..., ge=0, title="Patient Age", description="The age of the patient")] 

    weight: float = Annotated[float, Field(..., gt=0, strict = True)]  

    married: Annotated[bool, Field(default = None, description = " The patient is marred or not")]

    allergies: List[str] = Annotated[List[str], Field(default_factory=list, title="Patient Allergies", description="A list of allergies for the patient")]  

    contact_details: Dict[str, str] = Annotated[Dict[str, str], Field(default_factory=dict, title="Patient Contact Details", description="Contact details for the patient")]  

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

patient_info = {'name': 'Rahul','age': 30, 'weight': 75.3, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'email':'rahul.work32@gmail.com', 'ph no': '9846538445'}}
patient2 = patient(**patient_info)
insert_patient_data(patient2)
# update_patient_data(patient2)