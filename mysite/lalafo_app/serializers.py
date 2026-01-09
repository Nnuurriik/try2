from rest_framework import serializers
from .models import Category, Product, SubCategory

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'description', 'product_type',
                  'owner', 'phone_number', 'price', 'created_date', 'product_image']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']

class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_category = CategoryListSerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image', 'sub_category']

class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id', 'category_name', 'category_image']

class SubCategoryDetailSerializer(serializers.ModelSerializer):
    sub_product = ProductSerializer(many=True, read_only=True)
    class Meta:
        model = SubCategory
        fields = ['id', 'category_name', 'category_image', 'sub_product']
