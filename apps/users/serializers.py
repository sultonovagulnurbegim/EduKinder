from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'phone', 'first_name', 'last_name',
                  'avatar', 'user_type', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    kindergarten_name = serializers.CharField(source='kindergarten.name', read_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password', 'password2',
                  'first_name', 'last_name', 'user_type',
                  'kindergarten', 'kindergarten_name',]

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Passwords did not match.")
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)