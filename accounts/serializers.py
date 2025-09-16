from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
     
     class Meta:
          model = User
          fields = ['id', 'username', 'email', 'gender', 'address', 'is_stuff', 'is_superuser']

          read_only_fields = ['is_stuff', 'is_superuser']

class UserCreateSerializer(serializers.ModelSerializer):
      
     class Meta:
          model = User
          fields = ['id', 'username', 'email', 'gender', 'password', 'address']

     def create(self, validated_data):
          password = validated_data.pop('password', None)
          user = User(**validated_data)
          if password:
            user.set_password(password)
          user.save()
          return user

class UserUpdateSerializer(serializers.ModelSerializer):
     email = serializers.EmailField(read_only=True)
      
     class Meta:
          model = User
          fields = ['full_name', 'email', 'address', 'gender']
