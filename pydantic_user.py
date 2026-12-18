from pydantic import BaseModel

class User(BaseModel):
    id: int
    username: str
    email: str
    is_active: bool = True


user_data = {
    "id": 1,
    "username": "zara",
    "email": "zara.bond@gmail.com",
    "is_active": True
}

user= User(**user_data)

print(user)
print(user.is_active)


user_data = {
    "id": "one",
    "username": "zara",
    "email": "zara.bond@gmail.com",
    "is_active": True
}

invalid_user_data = User(**user_data)
print(invalid_user_data)

try:
    invalid_user_data = User(**user_data)
except Exception as error:
    print("ошибка валидации:", error)



