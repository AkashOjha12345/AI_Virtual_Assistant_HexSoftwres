from werkzeug.security import generate_password_hash, check_password_hash

# Simple in-memory user store. For production, replace with a database.
_users = {}

def register_user(username, password):
    if not username or not password:
        return False, "Username and password required"
    if username in _users:
        return False, "User already exists"
    _users[username] = generate_password_hash(password)
    return True, "Registered"

def authenticate_user(username, password):
    if username not in _users:
        return False
    return check_password_hash(_users[username], password)

def list_users():
    return list(_users.keys())
