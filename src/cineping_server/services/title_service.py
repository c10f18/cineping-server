from sqlalchemy.orm import Session

from cineping_server.models.title import TitleMaster, TitleAlias


class TitleService:
    def __init__(self, db: Session):
        self.db = db

    def get_all_active(self) -> list[TitleMaster]:
        return self.db.query(TitleMaster).filter(TitleMaster.is_active == True).order_by(TitleMaster.display_name).all()

    def get_by_id(self, title_id: int) -> TitleMaster | None:
        return self.db.query(TitleMaster).filter(TitleMaster.id == title_id).first()

    def search(self, query: str) -> list[TitleMaster]:
        """display_name 또는 alias로 검색"""
        pattern = f"%{query}%"
        by_name = self.db.query(TitleMaster).filter(TitleMaster.display_name.ilike(pattern), TitleMaster.is_active == True).all()
        by_alias = self.db.query(TitleMaster).join(TitleAlias).filter(TitleAlias.alias.ilike(pattern), TitleMaster.is_active == True).all()
        seen = set()
        result = []
        for t in by_name + by_alias:
            if t.id not in seen:
                seen.add(t.id)
                result.append(t)
        return result

    def create(self, display_name: str, normalized_name: str, **kwargs) -> TitleMaster:
        title = TitleMaster(display_name=display_name, normalized_name=normalized_name, **kwargs)
        self.db.add(title)
        self.db.flush()
        return title

    def add_alias(self, title_id: int, alias: str, chain_id: int | None = None) -> TitleAlias:
        title_alias = TitleAlias(title_master_id=title_id, alias=alias, chain_id=chain_id)
        self.db.add(title_alias)
        self.db.flush()
        return title_alias

    def get_title_entries_for_matcher(self) -> list[dict]:
        """cineping-core TitleMatcher용 엔트리 변환"""
        titles = self.get_all_active()
        entries = []
        for t in titles:
            aliases = [a.alias for a in t.aliases]
            entries.append({"id": t.id, "display_name": t.display_name, "aliases": aliases})
        return entries
