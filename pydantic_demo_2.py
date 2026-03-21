from pydantic import BaseModel,Field,EmailStr,field_validator,model_validator,computed_field
from typing import Dict, Optional

class Student(BaseModel):
    name: str= Field(min_length=2)
    age: int =Field(ge=1 , le=100)
    contact: str = Field(...,pattern=r'^[a-z0-9]{4}$')
    email: EmailStr
    emergency_contact: Dict[str,int]
    marks: int

    @field_validator('email')
    @classmethod
    def is_valid(cls, value):
        domain_name= value.split('@')[-1] 
        if domain_name!= 'google.com':
            raise ValueError("Invalid Email")
        return value
        
    @model_validator(mode='after')
    @classmethod
    def emergency_contact_check(cls,model):
        keys_upper={k.upper() for k in model.emergency_contact.keys()}
        if model.age<18 and 'FATHER' not in keys_upper:
            raise ('Father contact is mandatory')
        return model
    
    @computed_field
    @property
    def percentile(self)->float:
        return self.marks*33

stud_1 = {'name':'Shishir', 'age':19, 'contact': '1a31','email':'shishir@google.com','emergency_contact':{'mother':898989989},'marks':33}

sudent= Student(**stud_1)

print(sudent.model_dump(exclude= 'marks'))

