from django.shortcuts import render
from datetime import date

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


def home(request):
    return render(request, "home.html")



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