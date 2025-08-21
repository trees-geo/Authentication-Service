from rest_framework import serializers
from .models import User

class NewUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("id", "username", "email", "password", "phone", "age")

    def create(self, data):
        user = User.objects.create_user(
            username=data["username"],
            email=data.get("email"),
            password=data["password"],
            phone=data.get("phone"),
            age=data.get("age")
        )
        return user