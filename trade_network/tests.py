from datetime import datetime, timedelta

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from trade_network.models import Link, Product, Seller


class ProductTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(username="testuser", password="password", is_active=True)
        self.product = Product.objects.create(title="Test Product", model="Test model")
        self.client.force_authenticate(user=self.user)

    def test_product_create(self):
        """Тестирование создания продукта."""
        data = {"title": "New product"}
        response = self.client.post("/products/", data=data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.all().count(), 2)

    def test_product_retrieve(self):
        """Тестирование получения информации по продукту."""
        url = reverse("trade_network:product-detail", args=(self.product.pk,))
        response = self.client.get(url)
        data = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("title"), "Test Product")
        self.assertEqual(data.get("released_at"), None)

    def test_product_update(self):
        """Тестирование изменения продукта."""
        url = reverse("trade_network:product-detail", args=(self.product.pk,))
        data = {"model": "New model"}
        response = self.client.patch(url, data=data)
        result = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Product.objects.all().count(), 1)
        self.assertEqual(result.get("model"), "New model")

    def test_product_delete(self):
        """Тестирование удаления продукта."""
        url = reverse("trade_network:product-detail", args=(self.product.pk,))
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.all().count(), 0)

    def test_product_list(self):
        """Тестирование вывода списка продуктов."""
        response = self.client.get("/products/")
        result = {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [{"id": self.product.pk, "title": "Test Product", "model": "Test model", "released_at": None}],
        }

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), result)


class SellerTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(username="testuser", password="password", is_active=True)
        self.seller = Seller.objects.create(name="Test Seller", type="Factory", email="test@example.com")
        self.client.force_authenticate(user=self.user)

    def test_seller_create(self):
        """Тестирование создания продавца."""
        data = {"name": "New seller", "type": "Retail network"}
        response = self.client.post("/sellers/", data=data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Seller.objects.all().count(), 2)

    def test_seller_retrieve(self):
        """Тестирование получения информации по продавцу."""
        url = reverse("trade_network:seller-detail", args=(self.seller.pk,))
        response = self.client.get(url)
        data = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("name"), "Test Seller")
        self.assertEqual(data.get("country"), None)

    def test_seller_update(self):
        """Тестирование изменения данных продавца."""
        url = reverse("trade_network:seller-detail", args=(self.seller.pk,))
        data = {"country": "Russia"}
        response = self.client.patch(url, data=data)
        result = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Seller.objects.all().count(), 1)
        self.assertEqual(result.get("country"), "Russia")

    def test_seller_delete(self):
        """Тестирование удаления продавца."""
        url = reverse("trade_network:seller-detail", args=(self.seller.pk,))
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Seller.objects.all().count(), 0)

    def test_seller_list(self):
        """Тестирование вывода списка продавцов."""
        response = self.client.get("/sellers/")
        result = {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": self.seller.pk,
                    "name": "Test Seller",
                    "type": "Factory",
                    "email": "test@example.com",
                    "country": None,
                    "town": None,
                    "street": None,
                    "building": None,
                }
            ],
        }

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), result)


class LinkTestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create(username="testuser", password="password", is_active=True)
        self.product_1 = Product.objects.create(title="Test Product 1", model="Test model")
        self.product_2 = Product.objects.create(title="Test Product 2")
        self.seller_fac = Seller.objects.create(name="Test Factory", type="Factory", email="test@example.com")
        self.seller_rn = Seller.objects.create(name="Test RN", type="Retail network")
        self.seller_ie = Seller.objects.create(name="Test IE", type="Individual entrepreneur")
        self.link_0 = Link.objects.create(seller=self.seller_fac, level=0)
        self.link_0.products.set([self.product_1])
        self.client.force_authenticate(user=self.user)

    def test_link_create(self):
        """Тестирование создания звена."""
        data_rn = {"seller": self.seller_rn.pk, "supplier": self.link_0.pk}
        response_rn = self.client.post("/links/", data=data_rn)

        data_ie = {"seller": self.seller_ie.pk, "supplier": self.link_0.pk}
        response_ie = self.client.post("/links/", data=data_ie)

        data_fc = {"seller": self.seller_fac.pk}
        response_fc = self.client.post("/links/", data=data_fc)

        self.assertEqual(response_rn.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Link.objects.all().count(), 4)
        # Проверка присвоения уровней
        self.assertEqual(self.link_0.level, 0)
        self.assertEqual(response_rn.json().get("level"), 1)
        self.assertEqual(response_ie.json().get("level"), 1)
        self.assertEqual(response_fc.json().get("level"), 0)

    def test_link_retrieve(self):
        """Тестирование получения информации по звену."""
        url = reverse("trade_network:link-detail", args=(self.link_0.pk,))
        response = self.client.get(url)
        data = response.json()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(data.get("level"), 0)
        self.assertEqual(data.get("debt"), "0.00")

    def test_link_update(self):
        """Тестирование изменения звена."""
        url = reverse("trade_network:link-detail", args=(self.link_0.pk,))
        data = {"products": self.product_2.pk}
        response = self.client.patch(url, data=data)
        result = response.json()
        print(result)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Link.objects.all().count(), 1)
        self.assertEqual(result.get("products"), [self.product_2.pk])

    def test_link_delete(self):
        """Тестирование удаления звена."""
        url = reverse("trade_network:link-detail", args=(self.link_0.pk,))
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Link.objects.all().count(), 0)

    def test_link_list(self):
        """Тестирование вывода списка звеньев."""
        response = self.client.get("/links/")
        result = {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": self.link_0.pk,
                    "level": 0,
                    "debt": "0.00",
                    "seller": self.seller_fac.pk,
                    "supplier": None,
                    "products": [self.product_1.pk],
                }
            ],
        }

        # Выделение поля created_at для отдельной проверки поля
        datetime_result_str = response.json().get("results")[0].pop("created_at")
        date_format = "%Y-%m-%dT%H:%M:%S.%fZ"
        datetime_result_object = datetime.strptime(datetime_result_str, date_format)
        now = datetime.now()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), result)
        self.assertLess(datetime_result_object, now + timedelta(seconds=3))
