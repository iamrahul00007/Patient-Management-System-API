from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()


class Patient(BaseModel):

    id: Annotated[str, Field(..., description ='ID of the patient', example='P001')]
    name: Annotated[str, Field(..., description='Name of the patient', example='John Doe')]
    city: Annotated[str, Field(..., description='City of the patient', example='New York')]
    age: Annotated[int, Field(..., gt = 0, lt = 110, description='Age of the patient', example=30)]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient', example='male')]
    height: Annotated[float, Field(..., gt = 0, description='Height of the patient in meters', example=1.75)]
    weight: Annotated[float, Field(..., gt = 0, description='Weight of the patient in kilograms', example=70.5)]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 25:
            return "Normal weight"
        elif 25 <= self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(description='Name of the patient', example='John Doe')] = None
    city: Annotated[Optional[str], Field(description='City of the patient', example='New York')] = None
    age: Annotated[Optional[int], Field(gt=0, lt=110, description='Age of the patient', example=30)] = None
    gender: Annotated[Optional[Literal['male', 'female', 'others']], Field(description='Gender of the patient', example='male')] = None
    height: Annotated[Optional[float], Field(gt=0, description='Height of the patient in meters', example=1.75)] = None
    weight: Annotated[Optional[float], Field(gt=0, description='Weight of the patient in kilograms', example=70.5)] = None

#----------Load the Dataset as a json file----------#
def load_data():
    with open("patient.json", "r") as file:
        data = json.load(file)
    return data

def save_data(data):
    with open("patient.json", "w") as file:
        json.dump(data, file)
#-------------------API Endpoints-------------------#
@app.get("/")
def hello():
    return {"message": "Welcome to the Patient Management System API!! 😊"}

@app.get("/about")
def about():
    return {"message": """ This API is used for tacking the patient's records. This is a Fully functional API for tracking the patient's records. It has the following endpoints: 
    1. /view - To view all the patients records. 

    2. /view/{patient_id} - To view a specific patient's record by their ID. 

    3. /sort - To sort the patients records based on height, weight, or bmi in ascending or descending order.

    4. /create - To create a new patient's record.

    5. /edit/{patient_id} - To update an existing patient's record by their ID.

    6. /delete/{patient_id} - To delete a patient's record by their ID.
    """}

@app.get("/view")
def view():
    return load_data()

@app.get("/view/{patient_id}")
def view_patient(patient_id: str = Path(..., description="The ID of the patient to retrieve", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    
    raise HTTPException(status_code=404, detail=f"Check the Patient's ID because,There is no patient with {patient_id} ID in the records.")

#-----------------Sorting Endpoint with query parameters-----------------#
@app.get("/sort")
def sort_patients(sort_by: str = Query(..., description="Sorting the patients data on the basis of height, weight, bmi"), order: str = Query("asc", description = " Sorting operation is performed in asc or desc order")):
    valid_fields = ["height", "weight", "bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Valid fields are: {', '.join(valid_fields)}")

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order. Valid orders are: asc, desc")
    
    sort_order = True if order == "desc" else False
    data = load_data()
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by), reverse= sort_order)

    return sorted_data

#-----------------Create a new patient record -----------------#
@app.post("/create")
def create_patient(patient: Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail=f"Patient with ID {patient.id} already exists.")
    
    data[patient.id]=patient.model_dump(exclude={'id'})

    save_data(data)

    return JSONResponse(status_code=201, content={"message": "Patient created successfully"})

@app.put("/edit/{patient_id}")
def update_patient(patient_id: str, patient: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail=f"Patient with ID {patient_id} not found.")

    exiting_patient_info = data[patient_id]
    updated_patient_info = patient.model_dump(exclude_unset=True)

    if not updated_patient_info:
        raise HTTPException(status_code=400, detail="Provide at least one field to update.")

    null_fields = [key for key, value in updated_patient_info.items() if value is None]
    
    if null_fields:
        raise HTTPException(status_code=422, detail=f"Fields cannot be null: {', '.join(null_fields)}")

    for key, value in updated_patient_info.items():
        exiting_patient_info[key] = value

    exiting_patient_info['id'] = patient_id
    exiting_patient_info = Patient(**exiting_patient_info)

    exiting_patient_info = exiting_patient_info.model_dump(exclude = 'id')

    data[patient_id] = exiting_patient_info

    save_data(data)

    return JSONResponse(status_code=200, content={"message": "Patient updated successfully"})

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail=f"Patient with ID {patient_id} not found.")

    del data[patient_id]
    save_data(data)

    return JSONResponse(status_code=200, content={"message": "Patient deleted successfully"})


