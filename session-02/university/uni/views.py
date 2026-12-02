from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def hamava_login_view(request: HttpRequest) -> HttpResponse:
    """Render the Hamava educational portal login page (HTML-only)."""
    return render(request, "uni/hamava_login.html")
