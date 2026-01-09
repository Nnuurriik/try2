from django.urls import path, include
from rest_framework import routers
from .views import CategoryListViewSet, ProductViewSet, CategoryDetailViewSet

router = routers.DefaultRouter()
router.register(r'product', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),

    path('category/', CategoryListViewSet.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailViewSet.as_view(), name='category-detail'),
]
