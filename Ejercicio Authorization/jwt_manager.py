import jwt
from datetime import datetime, timedelta, timezone


class JWTManager:
    def __init__(self):
        self.algorithm = "RS256"
        self.access_expiration = 60 * 15
        self.refresh_expiration = 60 * 60 * 24 * 7
        
        with open("Ejercicio Authorization/rs256_keys/private_key.pem", "rb") as file:
            self.private_key = file.read()
        
        with open("Ejercicio Authorization/rs256_keys/public_key.pem", "rb") as file:
            self.public_key = file.read()


    def encode(self, data, expires_in):
        payload = {
            **data,
            "exp": datetime.now(timezone.utc) + timedelta(seconds=expires_in),
            "role": "user"
        }
        try:
            return jwt.encode(payload, self.private_key, algorithm=self.algorithm)
        except (jwt.PyJWTError, TypeError) as error:
            print(f"Error generando el token: {error}")
            return None


    def decode(self, token):
        try:
            return jwt.decode(token, self.public_key, algorithms=[self.algorithm])
        except jwt.PyJWTError as error:
            print(f"Token inválido: {error}")
            return None


    def generate_tokens(self, user_id):
        access_token = self.encode({"id": user_id, "type": "access"}, self.access_expiration)
        refresh_token = self.encode({"id": user_id, "type": "refresh"}, self.refresh_expiration)
        return access_token, refresh_token


    def decode_token(self, token, expected_type):
        decoded = self.decode(token)
        if decoded is None or decoded.get("type") != expected_type:
            return None
        return decoded