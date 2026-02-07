from itsdangerous import URLSafeTimedSerializer
import os
#from dotenv import load_dotenv

#load_dotenv() #.env variables are loaded

ADMIN_USERNAME = os.environ.get("User Name")
ADMIN_PASSWORD = os.environ.get("Password")    # you can hash later
SECRET = os.environ.get("SECRET_KEY")


if not all([ADMIN_USERNAME, ADMIN_PASSWORD, SECRET]):
    raise RuntimeError("Required security environment variables not set")

serializer = URLSafeTimedSerializer(SECRET)

def verify_admin_password(username: str, password: str) -> bool:
    """
    Simple admin login check against keepass credentials.
    """
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD

def create_session(username: str):
    return serializer.dumps({"user": username})

def validate_session(session_token: str, max_age: int):
    return serializer.loads(session_token, max_age=max_age)

def generate_csrf():
    return serializer.dumps("csrf")

def validate_csrf(token):
    serializer.loads(token)
