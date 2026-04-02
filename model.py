from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

class Customer(BaseModel):
    name : Annotated[str, Field(max_length=25, title='Name of the patient', description= 'Give the name of the customer in less than 25 characters')]
    email : EmailStr
    linkedin_url : AnyUrl
    age : int = Field(gt=0, lt=100, strict=True)
    height : float = Field(gt=0)
    weight : int = Field(gt=0)
    allergies : Annotated[List[str], Field(default=None,max_length=5)] 
    personal_info : Optional[Dict[str,str]] = None

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains :
            raise ValueError('Not a valid domain')
        
        return value

    @field_validator('name')
    @classmethod
    def name_cap(cls,value):
        return value.upper()
    

    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age < 18 and 'father_contact_no' not in model.personal_info:
            raise ValueError('Customers below 18 should have their fathers contact info')
        return model
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi


def addCustomer(customer : Customer):
    print(customer.name)
    print(customer.age)
    print(customer.email)
    print(customer.bmi)
    print("Added")

def updateCustomer(customer : Customer):
    print(customer.name)
    print(customer.age)
    print(customer.personal_info)
    print("Updated")

customer_info = {'name' : 'varun', 'email' : 'abcd@hdfc.com', 'linkedin_url' : 'https://linkedin.com','age' : 17, 'height' : 1.83, 'weight': 64,'personal_info' : {'phoneno' : '89193660436', 'father_contact_no' : '9999999999'}}
customer1 = Customer(**customer_info)
addCustomer(customer1)