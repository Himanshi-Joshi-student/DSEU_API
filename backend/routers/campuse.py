from fastapi import APIRouter, HTTPException,Depends
from database import campuses_collection, user_collection
from bson import ObjectId
from models.campuses import Campus
from dependencies.auth_dependecies import get_current_user

router = APIRouter(
    prefix="/campuses",
    tags=["campuses"],
)

@router.get("/")
def get_campuses():
    campuses = list(campuses_collection.find())
    for campus in campuses:
        campus["_id"] = str(campus["_id"])
    return campuses
@router.post("/create")
def create_campus(
    campus: Campus,
    current_user: dict = Depends(get_current_user)
):

    existing_campus = campuses_collection.find_one({"name": campus.name})
    if existing_campus:
        raise HTTPException(status_code=400, detail="Campus already exists")

    campuses_collection.insert_one({
        **campus.dict(),
        "admin_user_id": ObjectId(current_user["id"])  # logged in user id
    })

    return {"message": "Campus created successfully"}
@router.put("/update/{campus_id}")
def update_campus(campus_id: str, campus: Campus):
    existing_campus = campuses_collection.find_one({"_id": ObjectId(campus_id)})
    if not existing_campus:
        raise HTTPException(status_code=404, detail="Campus not found")

    campuses_collection.update_one({"_id": ObjectId(campus_id)}, {"$set": {"name": campus.name}})
    return {"message": "Campus updated successfully"}

@router.delete("/delete/{campus_id}")
def delete_campus(campus_id: str):
    existing_campus = campuses_collection.find_one({"_id": ObjectId(campus_id)})
    if not existing_campus:
        raise HTTPException(status_code=404, detail="Campus not found")
    
    campuses_collection.delete_one({"_id": ObjectId(campus_id)})
    return {"message": "Campus deleted successfully"}
