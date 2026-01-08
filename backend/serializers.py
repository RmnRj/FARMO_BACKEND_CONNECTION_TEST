from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import (
    Users, UsersProfile, Tokens, OTPs)


class UsersSerializer(serializers.ModelSerializer):
    """Serializer for Users model with password validation"""
    password = serializers.CharField(write_only=True, required=False, validators=[validate_password])
    
    class Meta:
        model = Users
        fields = '__all__'
    
    def create(self, validated_data):
        # Extract password from validated_data to handle hashing separately
        password = validated_data.pop('password', None)
        user = Users.objects.create(**validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
     


class UsersProfileSerializer(serializers.ModelSerializer):
    """Serializer for UsersProfile model"""
    class Meta:
        model = UsersProfile
        fields = '__all__'



class TokensSerializer(serializers.ModelSerializer):
    """Serializer for Tokens model"""
    class Meta:
        model = Tokens
        fields = '__all__'


class OTPSerializer(serializers.ModelSerializer):
    """Serializer for OTP model"""
    class Meta:
        model = OTPs
        fields = '__all__'