from rest_framework import serializers

from trade_network.models import Link, Product, Seller
from trade_network.validators import validate_debt, validate_factory_or_supplier


class ProductSerializer(serializers.ModelSerializer):
    """Стандартный сериализатор полей модели Product (Продукт)."""

    class Meta:
        model = Product
        fields = "__all__"


class SellerSerializer(serializers.ModelSerializer):
    """Стандартный сериализатор полей модели Seller (Продавец)."""

    class Meta:
        model = Seller
        fields = "__all__"


class LinkSerializer(serializers.ModelSerializer):
    """Стандартный сериализатор полей модели Link (звено/связь)."""

    class Meta:
        model = Link
        fields = "__all__"
        validators = [validate_factory_or_supplier, validate_debt]
