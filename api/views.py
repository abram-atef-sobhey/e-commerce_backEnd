from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.generics import CreateAPIView
from rest_framework.viewsets import ModelViewSet
from .seializers import *
from .models import *
# Create your views here.

class users(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = userSerializer
    permission_classes = [AllowAny]


class productViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = productSerializer
    permission_classes = [IsAuthenticated]


class categoriesViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = categorySerializer
    permission_classes = [IsAuthenticated]
