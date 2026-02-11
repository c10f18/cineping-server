from datetime import datetime, timezone

from sqlalchemy.orm import Session

from cineping_server.models.manual_inbox import ManualInboxCase


class InboxService:
    def __init__(self, db: Session):
        self.db = db

    def get_open_cases(self) -> list[ManualInboxCase]:
        return self.db.query(ManualInboxCase).filter(ManualInboxCase.status == "OPEN").order_by(ManualInboxCase.created_at.desc()).all()

    def get_by_id(self, case_id: int) -> ManualInboxCase | None:
        return self.db.query(ManualInboxCase).filter(ManualInboxCase.id == case_id).first()

    def create_or_update(self, raw_title: str, chain_id: int, suggested_id: int | None = None, **kwargs) -> ManualInboxCase:
        """기존 케이스가 있으면 업데이트, 없으면 생성"""
        case = self.db.query(ManualInboxCase).filter(ManualInboxCase.raw_title == raw_title, ManualInboxCase.chain_id == chain_id).first()
        if case:
            if suggested_id:
                case.suggested_title_master_id = suggested_id
            return case

        case = ManualInboxCase(raw_title=raw_title, chain_id=chain_id, suggested_title_master_id=suggested_id, **kwargs)
        self.db.add(case)
        self.db.flush()
        return case

    def resolve(self, case_id: int, title_master_id: int, resolved_by: str) -> ManualInboxCase | None:
        case = self.get_by_id(case_id)
        if not case:
            return None
        case.resolved_title_master_id = title_master_id
        case.status = "RESOLVED"
        case.resolved_by = resolved_by
        case.resolved_at = datetime.now(timezone.utc)
        self.db.flush()
        return case

    def ignore(self, case_id: int, resolved_by: str) -> ManualInboxCase | None:
        case = self.get_by_id(case_id)
        if not case:
            return None
        case.status = "IGNORED"
        case.resolved_by = resolved_by
        case.resolved_at = datetime.now(timezone.utc)
        self.db.flush()
        return case
