from django.shortcuts import redirect


class SubdomainRedirectMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        host = request.get_host().split(":")[0]

        if host == "admin.negofficial.com":
            if request.path == "/":
                return redirect("/django-admin/")

        if host == "staff.negofficial.com":
            if request.path == "/":
                return redirect("/staff/")

        return self.get_response(request)
