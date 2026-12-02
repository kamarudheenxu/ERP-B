from functools import wraps
from rest_framework import status
from rest_framework.response import Response


from functools import wraps
from rest_framework.response import Response
from rest_framework import status


def role_required(roles):

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user = request.user

            # ----------------------------
            # Authentication check
            # ----------------------------
            if not user.is_authenticated:
                return Response(
                    {
                        "StatusCode": 6001,
                        "message": {
                            "title": "Authentication Required",
                            "body": "You must be logged in to perform this action",
                        },
                    },
                    status=status.HTTP_401_UNAUTHORIZED,
                )

            # ----------------------------
            # Superuser bypass
            # ----------------------------
            if user.is_superuser:
                return view_func(request, *args, **kwargs)

            # ----------------------------
            # Role-based access
            # ----------------------------
            if getattr(user, "role", None) in roles:
                return view_func(request, *args, **kwargs)

            # ----------------------------
            # Denied
            # ----------------------------
            return Response(
                {
                    "StatusCode": 6001,
                    "message": {
                        "title": "Permission Denied",
                        "body": "You do not have permission to perform this action",
                    },
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        return _wrapped_view

    return decorator


def permission_required(permission_codes):
    """
    permission_codes: iterable of permission.code strings
    example: ["create_site", "update_site"]
    """

    permission_codes = set(permission_codes)

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            user = request.user

            # ----------------------------
            # Authentication check
            # ----------------------------
            if not user.is_authenticated:
                return Response(
                    {
                        "StatusCode": 6001,
                        "message": {
                            "title": "Authentication Required",
                            "body": "You must be logged in to perform this action",
                        },
                    },
                    status=status.HTTP_401_UNAUTHORIZED,
                )

            # ----------------------------
            # Superuser bypass
            # ----------------------------
            if user.is_superuser:
                return view_func(request, *args, **kwargs)

            # ----------------------------
            # Role check
            # ----------------------------
            role = getattr(user, "role", None)
            if not role:
                return Response(
                    {
                        "StatusCode": 6001,
                        "message": {
                            "title": "Permission Denied",
                            "body": "No role assigned to your account",
                        },
                    },
                    status=status.HTTP_403_FORBIDDEN,
                )

            # ----------------------------
            # Permission check
            # ----------------------------
            has_permission = role.permissions.filter(
                code__in=permission_codes
            ).exists()

            if has_permission:
                return view_func(request, *args, **kwargs)

            # ----------------------------
            # Denied
            # ----------------------------
            return Response(
                {
                    "StatusCode": 6001,
                    "message": {
                        "title": "Permission Denied",
                        "body": "You do not have the required permission to perform this action",
                    },
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        return _wrapped_view

    return decorator