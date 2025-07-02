from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name: str
    email:EmailStr
    age:int
    weight:float 
    married:bool
    
    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid=['hdfc.com','icici.com']
        domain_name=value.split('@')[-1]

        if domain_name not in valid:
            raise ValueError('Not valid email')
        return value
    
    @field_validator('name')
    @classmethod
    def name_validator(cls,value):
        return value.upper()
    
patient_info={'name' : 'drishti','email':'abc@hdfc.com', 'age':20 , 'weight':60.2 , 'married':False,'allergies':['pollen','dust'] , 'contact_details':{'email':'abcd@gmail.com' , 'phno':'0000000000'}}
patient1 = Patient(**patient_info)
