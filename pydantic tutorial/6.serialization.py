from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    state: str
    pin_code: str

class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address

#--------Address pydantic model-------------
address_info = {
    'street': '123 Main St',
    'city': 'Anytown',
    'state': 'CA',
    'pin_code': '12345'
}
address = Address(**address_info)
#--------Patient pydantic model with nested Address model------------------------------
patient_info = {
    'name': 'John Doe',
    'age': 30,
    'gender': 'Male',
    'address': address
}
patient = Patient(**patient_info)
# print(f"Name: {patient.name}")
# print(f"Age: {patient.age}")
# print(f"Gender: {patient.gender}")
# print(f"Street: {patient.address.street}")
# print(f"City: {patient.address.city}")
# print(f"State: {patient.address.state}")
# print(f"Pin Code: {patient.address.pin_code}")

temp = patient.model_dump(include = {'name', 'age'})
temp = patient.model_dump(exclude = {'address': {'pin_code','state'}})
temp = patient.model_dump(exclude_unset = True)
# temp_json = patient.model_dump_json()


print(temp)
print(type(temp))