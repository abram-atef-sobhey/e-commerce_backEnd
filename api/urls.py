from django.urls import path
from .views import productViewSet , categoriesViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('product', productViewSet, basename='product')
router.register('categories', categoriesViewSet, basename='categories')
urlpatterns = router.urls