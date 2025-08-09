from django.contrib.auth.models import User
from .models import *
from rest_framework.serializers import ModelSerializer

class userSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","password"]
        extra_kwargs = {"password": {"write_only" : True}}

    def create(self , validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class categorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'



class productSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


