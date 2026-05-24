from core.security import hash_password
from models.user import User
from models.role import Role
from fastapi import APIRouter, Depends, HTTPException
# from models.auth_schema import User
from database import user_collection, campuses_collection,allusers_collection
from dependencies.auth_dependecies import admin_required, get_current_user, superadmin_required
from bson import ObjectId

router = APIRouter(
    prefix="/users",
    tags=["/api/v1/users"],
)

@router.get("/greet")
def message():
    return {"message": "Hello World"}


@router.get("/")
def get_users(user = Depends(admin_required)):
    if user["role"] == "hq_admin":

        users = list(user_collection.find({}, {"password": 0}))

    else:

        users = list(user_collection.find(
            {"_id": user["_id"]},
            {"password": 0}
        ))

    for u in users:
        u["_id"] = str(u["_id"])

    return users



# @router.post("/create")
# def createUser(user: User = Depends(admin_required)):
#     data = user.dict()
#     campus=campuses_collection.find_one({"name":user.campus_id})
#     if not campus:
#         raise HTTPException(status_code=404, detail="Campus not found")
#     data["password"] = hash_password(user.password)
#     data["campus_id"] = ObjectId(campuses_collection.find_one({"name": user.campus_id})["_id"])

#     user_collection.insert_one(data)
#     return {"message": "User created successfully"}

@router.post("/")
def createUser(user: User , current_user: dict = Depends(admin_required)):

    existing_user = allusers_collection.find_one({"name": user.name})
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    allusers_collection.insert_one({
        **user.dict(),
        "password": hash_password(user.password),
        "campus_id": ObjectId(campuses_collection.find_one({"name": user.campus_id})["_id"]),
        "created_by": ObjectId(current_user["id"])
    })

    return {"message": "User created successfully"}

@router.put("/update/{user_id}")
def update_user(user_id:str,user:User ):
    existing_user = allusers_collection.find_one({"_id": ObjectId(user_id)})
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    allusers_collection.update_one({"_id": ObjectId(user_id)},{"$set": {"password": hash_password(user.password)}})
    return {"message": "User updated successfully"}


@router.get("/{user_id}")
def get_user(user_id: str):
    user = allusers_collection.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user["_id"] = str(user["_id"])
    return user

# @router.get("/users")
# def get_alluser(current_user: dict = Depends(admin_required)):
#     users = list(allusers_collection.find())
#     for user in users:
#         user["_id"] = str(user["_id"])
#     return users

@router.get("/users")
def get_users(user = Depends(admin_required)):
    if user["role"] == "hq_admin":

        users = list(allusers_collection.find({}, {"password": 0}))

    else:

        users = list(allusers_collection.find(
            {"_id": user["_id"]},
            {"password": 0}
        ))

    for u in users:
        u["_id"] = str(u["_id"])

    return users
