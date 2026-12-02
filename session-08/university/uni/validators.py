import re

from django.core.exceptions import ValidationError

COURSE_CODE_PATTERN = re.compile(r"^[0-9]{4}[A-Z]{2}$")


def validate_course_code(value: str) -> None:
    """Validate that course code has 4 ASCII digits followed by 2 uppercase English letters."""
    if not COURSE_CODE_PATTERN.fullmatch(value):
        raise ValidationError(
            "کد درس باید دقیقاً شامل ۴ عدد انگلیسی و سپس ۲ حرف بزرگ انگلیسی باشد (مثال: 1234AB)."
        )


def validate_professor_last_name(value: str) -> None:
    """Validate that professor's last name length is between 5 and 10 characters."""
    length = len(value.strip())
    if length < 5 or length > 10:
        raise ValidationError("طول نام خانوادگی استاد باید بین ۵ تا ۱۰ حرف باشد.")
