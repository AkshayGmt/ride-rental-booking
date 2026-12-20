import jwt
import datetime

SECRET_KEY = "your_secret_key"   # 🔐 keep safe

def create_jwt(driver_id, email):
    payload = {
        "driver_id": str(driver_id),
        "email": email,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)  # expires in 24h
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token

def verify_jwt(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return None  # token expired
    except jwt.InvalidTokenError:
        return None
