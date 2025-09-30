from fastapi import FastAPI
from module.routes import createUser, readUser, updateUser, deleteUser

app = FastAPI()

# include routers
app.include_router(createUser.router)
app.include_router(readUser.router)
app.include_router(updateUser.router)
app.include_router(deleteUser.router)
