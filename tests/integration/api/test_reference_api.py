import pytest


class TestReferenceAPI:
    def test_list_movies(self, client):
        """영화 목록 조회"""
        response = client.get("/api/v1/movies")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_list_chains(self, client):
        """체인 목록 조회"""
        response = client.get("/api/v1/chains")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_list_regions(self, client):
        """지역 목록 조회"""
        response = client.get("/api/v1/regions")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_list_sites(self, client):
        """사이트 목록 조회"""
        response = client.get("/api/v1/sites")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_search_movies(self, client):
        """영화 검색"""
        response = client.get("/api/v1/movies?q=test")
        assert response.status_code == 200
