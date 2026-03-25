from fastapi import FastAPI, Request, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from src.routers.items import router as items_router
from src.routers.users import router as users_router
from src.routers.orders import router as orders_router

app = FastAPI()

app.include_router(items_router)
app.include_router(users_router)
app.include_router(orders_router)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username != "johndoe" or form_data.password != "secret":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    return {
        "access_token": "fake-jwt-token",
        "token_type": "bearer"
    }


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-App_Name"] = "FastAPI_1"
    return response


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "error": str(exc),
        }
    )


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, FastAPI"}


@app.get("/crash")
def crash():
    return 1 / 0
