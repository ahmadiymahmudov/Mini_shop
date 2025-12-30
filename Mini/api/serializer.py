from rest_framework import serializers

from mini_shop import models


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Category()
        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Products()
        fields = "__all__"

class WishlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.WishlistItem()
        fields = "__all__"

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Cart()
        fields = "__all__"

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CartItem()
        fields = "__all__"


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Order()
        fields = "__all__"

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.OrderItem()
        fields = "__all__"