from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException
from models.users import Login, Register, ResponseSchema, TokenResponse
from sqlalchemy.orm import Session
from config import get_db
from passlib.context import CryptContext
from repository.users import UsersRepo, JWTRepo 
from tables.users import Users

router = APIRouter(
    tags={"Authentication"},
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# register user
@router.post("/signup")
async def signup(request: Register, db: Session = Depends(get_db)):
    try:
        # insert data
       _user = Users(
          username = request.username,
          hashed_password = pwd_context.hash(request.password),
          email = request.email,
          phone_number = request.phone_number,
          first_name = request.first_name,
          last_name = request.last_name)
       UsersRepo.insert(db, _user)
       return ResponseSchema(code="201",status="success",message="User created successfully").dict(exclude_none=True)
    except Exception as error:
        print(error.args)
        return ResponseSchema(code="500",status="error",message="User creation failed").dict(exclude_none=True)

# login user
@router.post("/login")
async def login(request: Login, db: Session = Depends(get_db)):
    try:
        # find user by username
        _user = UsersRepo.find_by_username(db, Users, request.username)

        if not pwd_context.verify(request.password, _user.hashed_password):
            return ResponseSchema(code="400",status="error",message="Invalid credentials").dict(exclude_none=True)

        # create token
        token = JWTRepo.generate_token({'sub': _user.username})
        return ResponseSchema(code="200",status="success",message="Login successful", result=TokenResponse(access_token=token, token_type="bearer")).dict(exclude_none=True)

    except Exception as error:
        error_message = str(error.args)
        print(error_message)
        return ResponseSchema(code="500",status="error",message="Login failed").dict(exclude_none=True)
