from rest_framework import serializers
from django.contrib.auth import get_user_model

Profile = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        # include whatever fields sir expects; example:
        fields = ("uuid", "username", "email", "first_name", "last_name", "role", "org")
        read_only_fields = ("uuid",)
