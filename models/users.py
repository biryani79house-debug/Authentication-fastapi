from typing import Generic, Optional, TypeVar
from pydantic import BaseModel, Field
from pydantic.generics import GenericModel

T = TypeVar('T')

# login

class Login(BaseModel):
    username: str = Field(..., example="johndoe")
    password: str = Field(..., example="strongpassword123")

# register

class Register(BaseModel):
    username: str = Field(..., example="johndoe")
    password: str = Field(..., example="strongpassword123")
    email: str = Field(..., example="johndoe@example.com")
    phone_number: Optional[str] = Field(None, example="+1234567890")
    first_name: Optional[str] = Field(None, example="John")
    last_name: Optional[str] = Field(None, example="Doe")
    

# user response model
class ResponseSchema(BaseModel):
    code : str = Field(..., example="200")
    status : str = Field(..., example="success")
    message : str = Field(..., example="User created successfully")
    result : Optional[T] = None

# token
class TokenResponse(BaseModel):
    access_token: str
    token_type: str

    