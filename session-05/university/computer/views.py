from django.http import HttpRequest, HttpResponse


def student_view(request: HttpRequest) -> HttpResponse:
    """Render the Computer Engineering Student page."""
    return HttpResponse("<h1>دانشکده کامپیوتر - بخش دانشجویان (Student)</h1>")


def profesor_view(request: HttpRequest) -> HttpResponse:
    """Render the Computer Engineering Professor page."""
    return HttpResponse("<h1>دانشکده کامپیوتر - بخش اساتید (Profesor)</h1>")


def accountant_view(request: HttpRequest) -> HttpResponse:
    """Render the Computer Engineering Accountant page."""
    return HttpResponse("<h1>دانشکده کامپیوتر - بخش حسابداری (Accountant)</h1>")
