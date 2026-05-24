from fastapi import FastAPI
from routers.auth import router as auth_router
from routers.users import router as users_router
from routers.campuse import router as campuses_router
app = FastAPI()

app.include_router(auth_router, prefix="/auth")
app.include_router(users_router, prefix="/users")
app.include_router(campuses_router, prefix="/campuses")