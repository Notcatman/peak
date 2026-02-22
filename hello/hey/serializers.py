from rest_framework import serializers
from .models import *

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent']

class ReviewSerializer(serializers.ModelSerializer):
    product_id = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all(), 
        source='product'
    )

    class Meta:
        model = Review
        fields = ['id', 'product_id', 'content', 'rating', 'user']

    def validate_product_id(self, value):

        if not Product.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("product id is invalid bro, product does not exist.")
        return value

class ProductSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, required=False, read_only=True) 

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'quantity', 'reviews']

    def create(self, validated_data):
        reviews_data = validated_data.pop('reviews', [])
        product = Product.objects.create(**validated_data)
        for review_data in reviews_data:
            Review.objects.create(product=product, **review_data)
            
        return product

    def update(self, instance, validated_data):
        
        validated_data.pop('reviews', None)
        return super().update(instance, validated_data)