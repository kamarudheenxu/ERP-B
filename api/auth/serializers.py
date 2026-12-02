from rest_framework_simplejwt.serializers import TokenObtainPairSerializer, TokenRefreshSerializer, TokenVerifySerializer
from rest_framework_simplejwt.exceptions import TokenError

from rest_framework import serializers

from users.models import User

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):
        try:
            data = super().validate(attrs)
        except TokenError as e:
            raise serializers.ValidationError(str(e))
        
        if self.user.is_superuser:
            role = "admin"
        else:
            role = "employee"

        return {
            "access": data["access"],
            "refresh": data["refresh"],
            "user": {
                "id": self.user.id,
                "username": self.user.username,
                "email": self.user.email,
                "role": role
            }
        }

class CustomTokenRefreshSerializer(TokenRefreshSerializer):
    pass

class CustomTokenVerifySerializer(TokenVerifySerializer):
    pass

class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id', 'slug', 'username', 'first_name', 'last_name',
        ]