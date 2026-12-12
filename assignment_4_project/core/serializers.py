# STUDENT TODO: Create authentication serializers

from djoser.serializers import UserCreateSerializer, UserSerializer

from .models import CustomUser


class CustomUserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = CustomUser
        fields = ("id", "username", "password", "email", "full_name", "role", "status")


class CustomUserSerializer(UserSerializer):
    class Meta(UserSerializer.Meta):
        model = CustomUser
        fields = ("id", "username", "email", "full_name", "role", "status")
        
        
        