from database import user_collection
from core.security import hash_password, verify_password, create_access_token, create_refresh_token
from utils.otp import generate_otp


def register_user(user):

    data = user.dict()

    data["password"] = hash_password(user.password)

    user_collection.insert_one(data)

    return {"message": "User registered"}


def login_user(data):

    user = user_collection.find_one({"email": data.email})

    if not user:
        return {"error": "User not found"}

    if not verify_password(data.password, user["password"]):
        return {"error": "Invalid password"}

    access = create_access_token({
        "id": str(user["_id"]),
        "role": user["role"]
    })

    refresh = create_refresh_token({
        "id": str(user["_id"])
    })

    return {
        "access_token": access,
        "refresh_token": refresh
    }


def forgot_password(email):

    user = user_collection.find_one({"email": email})

    if not user:
        return {"message": "User not found"}

    otp = generate_otp()

    user_collection.update_one(
        {"email": email},
        {"$set": {"otp": otp}}
    )

    return {"message": "OTP generated", "otp": otp}


def reset_password(data):

    user = user_collection.find_one({"email": data.email})

    if user["otp"] != data.otp:
        return {"error": "Invalid OTP"}

    hashed = hash_password(data.new_password)

    user_collection.update_one(
        {"email": data.email},
        {"$set": {"password": hashed}}
    )

    return {"message": "Password updated"}