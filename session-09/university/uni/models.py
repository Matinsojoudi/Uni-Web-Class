from django.db import models

from .validators import validate_course_code, validate_professor_last_name


class Professor(models.Model):
    """Model representing a university professor (استاد)."""

    first_name = models.CharField(max_length=100, verbose_name="نام")
    last_name = models.CharField(
        max_length=100,
        validators=[validate_professor_last_name],
        verbose_name="نام خانوادگی",
    )
    professor_code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="کد استادی",
    )
    department = models.CharField(
        max_length=120,
        default="مهندسی کامپیوتر",
        verbose_name="دانشکده",
    )

    class Meta:
        verbose_name = "استاد"
        verbose_name_plural = "اساتید"

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name} ({self.professor_code})"


class Course(models.Model):
    """Model representing a university course (درس)."""

    title = models.CharField(max_length=150, verbose_name="عنوان درس")
    code = models.CharField(
        max_length=20,
        unique=True,
        validators=[validate_course_code],
        verbose_name="کد درس",
    )
    units = models.PositiveSmallIntegerField(default=3, verbose_name="تعداد واحد")
    professor = models.ForeignKey(
        Professor,
        on_delete=models.CASCADE,
        related_name="courses",
        verbose_name="استاد",
    )

    class Meta:
        verbose_name = "درس"
        verbose_name_plural = "دروس"

    def __str__(self) -> str:
        return f"{self.title} ({self.code}) - {self.units} واحد"
