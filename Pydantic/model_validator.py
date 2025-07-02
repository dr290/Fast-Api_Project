from pydantic import BaseModel,EmailStr,AnyUrl,Field,model_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name: str 
    email:EmailStr
    age:int 
    weight:float 
    married:bool 
    allergies:List[str] 
    contact_details:Dict[str,str]


    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age>60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient needs to have an emergency contact')
        return model
    
patient_info={'name' : 'drishti','email':'abc@gmail.com', 'age':70 , 'weight':60.2 , 'married':False,'allergies':['pollen','dust'] , 'contact_details':{'email':'abcd@gmail.com' , 'phno':'0000000000','emergency':'0909878909'}}
patient1 = Patient(**patient_info)
