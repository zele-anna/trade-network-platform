from rest_framework import serializers


def validate_factory_or_supplier(value):
    """Валидация заполнения полей: либо тип продавца "Завод", либо необходимо указать поставщика."""
    seller = dict(value).get("seller")
    supplier = dict(value).get("supplier")
    if seller:
        if seller.type == "Factory" and supplier:
            raise serializers.ValidationError("Для завода не может быть указан поставщик.")
        elif seller.type != "Factory" and not supplier:
            raise serializers.ValidationError("Для розничной сети или ИП должен быть указан поставщик.")


def validate_debt(value):
    """Запрет изменения поля "Задолженность перед поставщиком"."""
    debt = dict(value).get("debt")
    if debt:
        raise serializers.ValidationError("Запрещено изменять задолженность перед поставщиком.")
