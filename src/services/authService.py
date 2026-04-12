import hashlib

class AuthService:
    def __init__(self, user_dao):
        self.user_dao = user_dao

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def login(self, username: str, password: str) -> dict | None:
        username = username.strip()
        password = password.strip()

        user = self.user_dao.find_by_username(username)
        print("USERNAME:", username)
        print("PASSWORD:", password)
        print("USER FROM DB:", user)

        if not user:
            return None

        password_hash = self.hash_password(password)

        print("INPUT HASH:", password_hash)
        print("DB HASH:", user["password_hash"])

        if user["password_hash"] != password_hash:
            return None

        return {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
            "passport_data": user["passport_data"],
            "full_name": user.get("full_name")
        }

    def register(self, username: str, password: str, passport_data: str, full_name: str) :
        username = username.strip()
        password = password.strip()
        passport_data = passport_data.strip()
        full_name = (full_name or "").strip()


        existing = self.user_dao.find_by_username(username)
        if existing:
            raise Exception("Користувач вже існує")

        password_hash = self.hash_password(password)

        self.user_dao.create_user(
            username,
            password_hash,
            "client",
            passport_data,
            full_name
        )