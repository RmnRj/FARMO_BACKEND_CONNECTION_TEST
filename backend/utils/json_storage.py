import json
import os
from django.contrib.auth.hashers import make_password, check_password

JSON_FILE = os.path.join(os.path.dirname(__file__), 'demo_users.json')

def load_users():
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r') as f:
            return json.load(f)
    return {"demo_users": []}

def save_users(data):
    with open(JSON_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_user(identifier, is_admin=False):
    data = load_users()
    for user in data['demo_users']:
        if (user['user_id'] == identifier or user['phone'] == identifier) and user['is_admin'] == is_admin:
            return user
    return None

def verify_password(user, password):
    return check_password(password, user['password_hash'])

def create_user(user_data):
    data = load_users()
    user_data['password_hash'] = make_password(user_data['password'])
    data['demo_users'].append(user_data)
    save_users(data)
