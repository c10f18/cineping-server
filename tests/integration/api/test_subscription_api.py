import pytest


class TestSubscriptionAPI:
    def test_subscribe(self, client):
        """구독 신청"""
        response = client.post("/api/v1/subscribe", json={"email": "test@example.com"})
        assert response.status_code == 201
        data = response.json()
        assert "subscription_id" in data
        assert "구독" in data["message"]

    def test_subscribe_with_filters(self, client):
        """필터 조건 포함 구독"""
        response = client.post("/api/v1/subscribe", json={"email": "test@example.com", "title_master_id": 1, "version": "SUB"})
        assert response.status_code == 201

    def test_subscribe_invalid_email(self, client):
        """잘못된 이메일 형식"""
        response = client.post("/api/v1/subscribe", json={"email": "not-an-email"})
        assert response.status_code == 422

    def test_cancel_invalid_token(self, client):
        """잘못된 취소 토큰"""
        response = client.delete("/api/v1/subscriptions/invalid-token")
        assert response.status_code == 404
