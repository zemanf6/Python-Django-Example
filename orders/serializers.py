from rest_framework import serializers

from orders.models import Order


class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = Order
        fields = ["id", "customer_name", "product", "product_name", "quantity", "created_at"]
