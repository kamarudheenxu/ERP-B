from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import PermissionDenied
from django.http import Http404


def custom_exception_handler(exc, context):
    """
    Centralized error handling for entire API
    """

    response = exception_handler(exc, context)

    # If DRF already handled it
    if response is not None:
        return Response(
            {
                "message": "Request failed",
                "errors": response.data,
            },
            status=response.status_code,
        )

    # Permission denied
    if isinstance(exc, PermissionDenied):
        return Response(
            {
                "message": "Permission denied",
            },
            status=status.HTTP_403_FORBIDDEN,
        )

    # Not found
    if isinstance(exc, Http404):
        return Response(
            {
                "message": "Resource not found",
            },
            status=status.HTTP_404_NOT_FOUND,
        )

    # Unhandled exception (500)
    return Response(
        {
            "message": "Internal server error",
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )