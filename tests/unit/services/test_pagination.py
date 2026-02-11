import pytest

from cineping_server.utils.pagination import PageParams, PageResult


class TestPagination:
    def test_page_params_offset(self):
        p = PageParams(page=3, size=20)
        assert p.offset == 40
        assert p.limit == 20

    def test_page_result_total_pages(self):
        r = PageResult(items=[], total=55, page=1, size=20)
        assert r.total_pages == 3

    def test_page_result_has_next(self):
        r = PageResult(items=[], total=55, page=1, size=20)
        assert r.has_next is True

    def test_page_result_no_next(self):
        r = PageResult(items=[], total=55, page=3, size=20)
        assert r.has_next is False

    def test_page_result_has_prev(self):
        r = PageResult(items=[], total=55, page=2, size=20)
        assert r.has_prev is True

    def test_page_result_no_prev(self):
        r = PageResult(items=[], total=55, page=1, size=20)
        assert r.has_prev is False
