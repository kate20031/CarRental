from src.models.baseModel import BaseModel


class UserModel(BaseModel):
    def __init__(
        self,
        id=None,
        username=None,
        password_hash=None,
        full_name=None,
        role="client",
        created_at=None
    ):
        super().__init__(
            id=id,
            username=username,
            password_hash=password_hash,
            full_name=full_name,
            role=role,
            created_at=created_at
        )

    def is_admin(self):
        return self.role == "admin"

    def is_client(self):
        return self.role == "client"