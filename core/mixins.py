from django.conf import settings
from django.utils import timezone
from django.db import models
from rest_framework import serializers
from datetime import datetime
from rest_framework.response import Response
from rest_framework import status


class RepMixin(serializers.Serializer):
    """
    Minimal representation mixin:
    - Supports dynamic field inclusion via display_fields
    - Converts choice fields to {id, name}
    """

    def __init__(self, *args, **kwargs):
        self.display_fields = kwargs.pop("display_fields", None)
        super().__init__(*args, **kwargs)

    def get_fields(self):
        """
        DRF-safe dynamic field filtering
        """
        fields = super().get_fields()

        if self.display_fields:
            allowed = set(self.display_fields)
            fields = {k: v for k, v in fields.items() if k in allowed}

        return fields

    def to_representation(self, instance):
        data = super().to_representation(instance)

        # Convert choice fields to {id, name}
        for field_name, field in self.fields.items():
            if hasattr(field, "choices") and field.choices:
                value = getattr(instance, field_name, None)
                if value is not None:
                    display = getattr(
                        instance,
                        f"get_{field_name}_display",
                        None
                    )
                    if callable(display):
                        data[field_name] = {
                            "id": value,
                            "name": display(),
                        }

        return data

class ApiResponseMixin:
    def success(self, data=None, message="Success", status_code=status.HTTP_200_OK):
        return Response(
            {
                "message": message,
                "data": data,
            },
            status=status_code,
        )