import json
import os

from typing import List, Optional
from models.user import User 

DATA_FILE = "users.json"

def load_users() -> List[User]:
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        data = json.load(f)
        return [User(**item) for item in data]
        




def save_users(users: List[User]) -> None:
   
    with open(DATA_FILE, 'w') as f:
        json.dump([u.__dict__ for u in users], f, indent=2)



def save_user(user: User) -> User:
    users = load_users()
    if users:
        user.id = max(u.id for u in users ) + 1

    else:
        user.id = 1
    users.append(user)
    save_users(users)
    return user

def find_by_id(user_id: int) -> Optional[User]:
    users = load_users()
    return next((u for u in users if u.id == user_id), None)


def update_user(user: User) -> User:
    users = load_users()
    user_to_update = next((u for u in users if u.id == user.id), None)

    if not user_to_update:
        raise ValueError("User not found")

    user_to_update.name = user.name
    user_to_update.email = user.email
    save_users(users)
    return user


def delete_user(user_id: int) -> bool: 
    users = load_users()
    user_to_delete = next((u for u in users if u.id == user_id), None)
    if not user_to_delete:
        return False
    
    users.remove(user_to_delete)
    save_users(users)
    return True