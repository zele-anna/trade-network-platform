from django.db import models


class Product(models.Model):
    """Модель товара (продукта)."""

    title = models.CharField(max_length=255, verbose_name="Наименование продукта")
    model = models.CharField(max_length=255, verbose_name="Модель", blank=True, null=True)
    released_at = models.DateField(verbose_name="Дата выхода продукта на рынок", blank=True, null=True)

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"

    def __str__(self):
        return f"{self.title} {self.model}"


class Seller(models.Model):
    """Модель продавца и его контактов."""

    TYPE_OPTIONS = [
        ("Factory", "Завод"),
        ("Retail network", "Розничная сеть"),
        ("Individual entrepreneur", "Индивидуальный предприниматель"),
    ]

    name = models.CharField(max_length=255, verbose_name="Наименование продавца")
    type = models.CharField(max_length=50, choices=TYPE_OPTIONS, verbose_name="Тип продавца")
    email = models.EmailField(verbose_name="Email", blank=True, null=True)
    country = models.CharField(max_length=255, verbose_name="Страна", blank=True, null=True)
    town = models.CharField(max_length=255, verbose_name="Город", blank=True, null=True)
    street = models.CharField(max_length=255, verbose_name="Улица", blank=True, null=True)
    building = models.CharField(max_length=255, verbose_name="Номер дома", blank=True, null=True)

    class Meta:
        verbose_name = "Продавец"
        verbose_name_plural = "Продавцы"

    def __str__(self):
        return f"{self.type} {self.name} ({self.country})"


class Link(models.Model):
    """Модель звена сети."""

    seller = models.ForeignKey(Seller, on_delete=models.CASCADE, verbose_name="Продавец")
    products = models.ManyToManyField(Product, verbose_name="Продукты", blank=True)
    supplier = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        verbose_name="Поставщик",
        blank=True,
        null=True,
    )
    level = models.PositiveSmallIntegerField(verbose_name="Уровень", blank=True, null=True)
    debt = models.DecimalField(
        max_digits=15, decimal_places=2, verbose_name="Задолженность перед поставщиком (руб.)", default=0
    )
    created_at = models.DateTimeField(verbose_name="Дата и время создания", auto_now_add=True)

    class Meta:
        verbose_name = "Связь"
        verbose_name_plural = "Связи"

    def __str__(self):
        return f"{self.seller.type} {self.seller.name} (уровень {self.level})"
