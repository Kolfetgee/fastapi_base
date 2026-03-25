from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from src.schemas import User
from src.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@router.get("/me-token")
def read_users_me_token(token: str = Depends(oauth2_scheme)):
    return {"token": token}


@router.get("/me")
def read_current_user(current_user: dict = Depends(get_current_user)):
    return current_user


@router.post("/",  response_model=User)
def create_user(user: User) -> User:
    return user
