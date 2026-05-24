from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["fastapi_auth"]

user_collection = db["users"]

allusers_collection = db["allusers"]

campuses_collection = db["campuses"]

items_collection = db["items"]

hq_stock_collection = db["hq_stock"]

gem_purchases_collection = db["gem_purchases"]

requests_collection = db["requests"]

dispatches_collection = db["dispatches"]

assests_collection = db["assests"]

campus_stock_collection = db["campus_stock"]

