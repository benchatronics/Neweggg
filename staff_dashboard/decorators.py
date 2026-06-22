from functools import wraps
from django.http import Http404


def staff_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_staff:
            raise Http404

        return view_func(
            request,
            *args,
            **kwargs
        )

    return wrapper