from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet

from trade_network.models import Link, Product, Seller
from trade_network.pagination import CustomPagination
from trade_network.permissions import IsActiveUser
from trade_network.serializers import LinkSerializer, ProductSerializer, SellerSerializer


class ProductViewSet(ModelViewSet):
    """Эндпоинт-сет для работы с продуктами."""

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = CustomPagination
    permission_classes = [IsActiveUser]


class SellerViewSet(ModelViewSet):
    """Эндпоинт-сет для работы с продавцами."""

    queryset = Seller.objects.all()
    serializer_class = SellerSerializer
    pagination_class = CustomPagination
    permission_classes = [IsActiveUser]


class LinkViewSet(ModelViewSet):
    """Эндпоинт-сет для работы со связями (звеньями сети)."""

    queryset = Link.objects.all()
    serializer_class = LinkSerializer
    pagination_class = CustomPagination
    permission_classes = [IsActiveUser]
    filter_backends = [
        DjangoFilterBackend,
    ]
    filterset_fields = ("seller__country",)

    def perform_create(self, serializer):
        """Определение уровня звена."""
        link = serializer.save()
        if link.seller.type == "Factory":
            link.level = 0
        else:
            link.level = link.supplier.level + 1
        link.save()
