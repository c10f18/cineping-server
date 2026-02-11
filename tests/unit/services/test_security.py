import pytest

from cineping_server.utils.security import generate_token, hash_token, verify_password, get_password_hash, create_access_token, decode_access_token


class TestSecurity:
    def test_generate_token_unique(self):
        """토큰 고유성 확인"""
        t1 = generate_token()
        t2 = generate_token()
        assert t1 != t2
        assert len(t1) > 20

    def test_hash_token_consistent(self):
        """동일 토큰 해시 일관성"""
        token = "test-token"
        h1 = hash_token(token)
        h2 = hash_token(token)
        assert h1 == h2

    def test_hash_token_different(self):
        """다른 토큰 다른 해시"""
        h1 = hash_token("token-1")
        h2 = hash_token("token-2")
        assert h1 != h2

    def test_password_hash_and_verify(self):
        """비밀번호 해싱/검증"""
        password = "my-secure-password"
        hashed = get_password_hash(password)
        assert verify_password(password, hashed)
        assert not verify_password("wrong-password", hashed)

    def test_access_token_roundtrip(self):
        """JWT 생성/디코드"""
        data = {"sub": "admin", "admin_id": 1}
        token = create_access_token(data)
        decoded = decode_access_token(token)
        assert decoded["sub"] == "admin"
        assert decoded["admin_id"] == 1
