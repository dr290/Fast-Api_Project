from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name: Annotated[str , Field(max_length=50,title='Name of the Patient',description='Give name of the patient in less than 50 characters')]
    email:EmailStr
    #linkedin_url=Optional[AnyUrl]
    age:int = Field(gt=0)
    weight:float = Annotated[Field(gt=0 , strict=True)]
    married:Annotated[bool , Field(default=None , description='Is the patient married or not')]
    allergies:Annotated[Optional[List[str]] , Field(default=None ,max_length=5)]
    contact_details:Dict[str,str]

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Updated")

patient_info={'name' : 'drishti','email':'abc@gmail.com', 'age':20 , 'weight':60.2 , 'married':False,'allergies':['pollen','dust'] , 'contact_details':{'email':'abcd@gmail.com' , 'phno':'0000000000'}}
patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)
