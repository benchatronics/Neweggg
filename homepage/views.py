from django.shortcuts import render
from datetime import date

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def home(request):
    return render(request, "home.html")

def csrf_failure(

    request,

    reason="",

):

    return render(

        request,

        "errors/403.html",

        {

            "reason": reason,

        },

        status=403,

    )


@login_required
def secure_links_login(request):

    today = date.today().strftime(
        "%d%m%Y"
    )

    expected_password = (
        f"{request.user.username}"
        f"{today}"
    ).lower()

    error = None

    if request.method == "POST":

        password = (
            request.POST.get(
                "password",
                ""
            )
            .strip()
            .lower()
        )

        if password == expected_password:

            request.session[
                "private_links_access"
            ] = True

            return redirect(
                "private_links"
            )

        error = (
            "Invalid access code."
        )

    return render(
        request,
        "private_login.html",
        {
            "error": error
        }
    )

@login_required
def private_links(request):

    if not request.session.get(
        "private_links_access"
    ):
        return redirect(
            "private_login"
        )

    return render(
        request,
        "private_links.html"
    )




def error_400(request, exception):
    return render(request, "errors/400.html", status=400)


def error_403(request, exception):
    return render(request, "errors/403.html", status=403)


def error_404(request, exception):
    return render(request, "errors/404.html", status=404)


def error_500(request):
    return render(request, "errors/500.html", status=500)


def error_405(request, exception=None):
    return render(request, "errors/405.html", status=405)


def error_408(request, exception=None):
    return render(request, "errors/408.html", status=408)


def error_429(request, exception=None):
    return render(request, "errors/429.html", status=429)


def error_502(request, exception=None):
    return render(request, "errors/502.html", status=502)


def error_503(request, exception=None):
    return render(request, "errors/503.html", status=503)