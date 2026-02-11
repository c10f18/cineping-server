from pathlib import Path
from jinja2 import Environment, FileSystemLoader

_TEMPLATE_DIR = Path(__file__).parent / "templates"
_env = Environment(loader=FileSystemLoader(str(_TEMPLATE_DIR)), autoescape=True)


class EmailRenderer:
    """이메일 템플릿 렌더링"""

    @staticmethod
    def render(template_name: str, **context) -> str:
        template = _env.get_template(template_name)
        return template.render(**context)

    @classmethod
    def verification_email(cls, verify_url: str, email: str) -> str:
        return cls.render("verification.html", verify_url=verify_url, email=email)

    @classmethod
    def booking_alert_email(cls, movie_name: str, theater_name: str, show_date: str, show_time: str, booking_url: str | None = None, cancel_url: str | None = None) -> str:
        return cls.render("booking_alert.html", movie_name=movie_name, theater_name=theater_name, show_date=show_date, show_time=show_time, booking_url=booking_url, cancel_url=cancel_url)
