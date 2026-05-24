from models.role import Role
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from jose import ExpiredSignatureError, JWTError, jwt
from core.security import SECRET_KEY, ALGORITHM

security = HTTPBearer()


def require_roles(role: Role):
    def checker(user_role: Role):
        if user_role != role:
            raise HTTPException(status_code=403, detail="Not allowed")
        return user_role
    return checker
# Get current user from token

def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload

# Admin Role-based dependencies

def admin_required(user=Depends(get_current_user)):
    if user["role"] not in ["hq_admin", "campus_admin"]:
        raise HTTPException(status_code=403, detail="Admin only")
    return user

# SuperAdmin Role-based dependencies 

def superadmin_required(user=Depends(get_current_user)):

    if user["role"] != "SuperAdmin":
        raise HTTPException(status_code=403, detail="Super Admin only")

    return user

# HQ Staff Role-based dependencies

def  hq_staff_required(user=Depends(get_current_user)):

    if user["role"] != "HQ_Staff":
        raise HTTPException(status_code=403, detail="HQ Staff only")

    return user

# Campus Admin Role-based dependencies

def campus_admin_required(user=Depends(get_current_user)):

    if user["role"] != "Campus_Admin":
        raise HTTPException(status_code=403, detail="Campus Admin only")

    return user

# Campus Staff Role-based dependencies

def campus_staff_required(user=Depends(get_current_user)):

    if user["role"] != "Campus_Staff":
        raise HTTPException(status_code=403, detail="Campus Staff only")

    return user