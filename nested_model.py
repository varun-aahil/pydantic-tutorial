from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state : str
    pin : int

class Customer(BaseModel):
    name : str
    age : int
    gender : str
    address : Address

address_dict = {'city' : 'Banglore', 'state' : 'Karnataka', 'pin' : 560066}
address1 = Address(**address_dict)

cust1 = {'name' : 'Varun', 'age' : 21, 'gender' : 'male', 'address' : address1}

customer1 = Customer(**cust1)

print(customer1)
print(customer1.address.pin)

export_dict = customer1.model_dump()
# Parameters like include = [], exclude = [] can be used
# For nested Fields like Address in this case we do include/exclude = {'address':['state]}
 
# There is also another parameter exclude_unset = True what this does is if there are any optional fields in your data and are not inputted while creating a object it will be replaced with default value but by using this parameter set true when exporting the model that value will be dropped. 

export_json = customer1.model_dump_json()

print(export_dict)
print(type(export_dict))