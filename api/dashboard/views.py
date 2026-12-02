from rest_framework import status
from rest_framework.views import APIView

from django.db.models import Sum
from django.db.models.functions import TruncMonth
from datetime import datetime

from core.utils import api_response
    
# --------------------------------------------------
# DASHBOARD VIEW
# --------------------------------------------------
class Dashboard(APIView):
    def get(self, request, *args, **kwargs):
        return api_response(
            message="Dashboard data retrieved successfully",
            data=None,
            status=status.HTTP_200_OK
        )