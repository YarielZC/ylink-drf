from rest_framework import serializers
from django.contrib.auth.models import User

# class UserSerializer(serializers.ModelSerializer):
    
#     confirm_password = serializers.CharField()

#     class Meta:
#         model = User
#         fields = [
#             'username',
#             'password',
#             'confirm_password'
#         ]


class UserUpdateReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
        ]


class UserCreateSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(required=True, write_only=True, label='Password Confirm')
    
    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'confirm_password'
        ]

    def validate(self, attrs):
        if attrs['confirm_password'] == attrs['password']:
            return attrs
        raise serializers.ValidationError('Passwords not match')
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')

        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data['email']
        )

        return user