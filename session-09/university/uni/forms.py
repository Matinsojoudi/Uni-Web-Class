from django import forms

from .models import Course, Professor


class ProfessorForm(forms.ModelForm):
    """Form for creating a new Professor record."""

    class Meta:
        model = Professor
        fields = ["first_name", "last_name", "professor_code", "department"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "مثال: علی"}),
            "last_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "بین ۵ تا ۱۰ حرف (مثال: محمدیان)"}
            ),
            "professor_code": forms.TextInput(attrs={"class": "form-control", "placeholder": "مثال: 1003"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
        }
        help_texts = {
            "last_name": "طول نام خانوادگی استاد باید بین ۵ تا ۱۰ حرف باشد.",
        }


class CourseForm(forms.ModelForm):
    """Form for creating a new Course record."""

    class Meta:
        model = Course
        fields = ["title", "code", "units", "professor"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "مثال: مهندسی نرم‌افزار"}),
            "code": forms.TextInput(
                attrs={"class": "form-control", "dir": "ltr", "placeholder": "مثال: 1234AB"}
            ),
            "units": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 6}),
            "professor": forms.Select(attrs={"class": "form-select"}),
        }
        help_texts = {
            "code": "فرمت کد درس: ۴ عدد انگلیسی و سپس ۲ حرف بزرگ انگلیسی (مثال: 1234AB).",
        }
