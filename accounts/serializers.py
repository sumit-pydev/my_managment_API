from rest_framework import serializers
from .models import User

class UserSerializers(serializers.ModelSerializer):
     
     class Meta:
          model = User
          fields = ['id', 'username', 'email', 'gender', 'address', 'is_stuff', 'is_superuser']

          read_only_fields = ['is_stuff', 'is_superuser']

class UserCreateSerializers(serializers.ModelSerializer):
     password = serializers.CharField(Write_only=True, required=True)

     class Meta:
          model = User
          fields = ['id', 'username', 'email', 'gender', 'password', 'address']

     def create(self, validated_data):
          password = validated_data.pop('password')
          user = User(**validated_data)
          user.set_password(password)
          user.save()
          return user

class UserUpdateSerializers(serializers.ModelSerializer):
      
     class Meta:
          model = User
          fields = ['full_name', 'email', 'address', 'gender']