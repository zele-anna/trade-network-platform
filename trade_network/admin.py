from django.contrib import admin, messages

from trade_network.models import Link, Product, Seller


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Настройка отображения продуктов в административной панели."""

    list_display = ("id", "title", "released_at")


@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    """Настройка отображения продавцов в административной панели."""

    list_display = ("id", "name", "type", "email", "country")


@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    """Настройка отображения связей (звеньев сети) в административной панели."""

    list_display = ("id", "seller__name", "seller__town", "supplier", "level", "debt")
    list_filter = ("seller__type", "seller__town")
    actions = [
        "nullify",
    ]

    @admin.action(description="Обнулить задолженность")
    def nullify(self, request, queryset):
        """Функция обнуления задолженности продавца перед поставщиком."""
        queryset.update(debt=0)
        updated_count = queryset.update(debt=0)
        self.message_user(request, f"Обнулено задолженностей: {updated_count}", messages.SUCCESS)

    # Наименования быстрых действий в административной панели
    nullify.short_description = "Обнулить задолженность"
