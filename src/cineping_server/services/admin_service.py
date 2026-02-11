from sqlalchemy.orm import Session

from cineping_server.models.admin import AdminUser
from cineping_server.utils.security import verify_password, get_password_hash, create_access_token


class AdminService:
    def __init__(self, db: Session):
        self.db = db

    def authenticate(self, username: str, password: str) -> str | None:
        """로그인 처리. 성공 시 JWT 반환"""
        admin = self.db.query(AdminUser).filter(AdminUser.username == username, AdminUser.is_active == True).first()
        if not admin or not verify_password(password, admin.password_hash):
            return None
        return create_access_token({"sub": admin.username, "admin_id": admin.id})

    def create_admin(self, username: str, password: str) -> AdminUser:
        admin = AdminUser(username=username, password_hash=get_password_hash(password))
        self.db.add(admin)
        self.db.flush()
        return admin

    def get_by_username(self, username: str) -> AdminUser | None:
        return self.db.query(AdminUser).filter(AdminUser.username == username).first()
