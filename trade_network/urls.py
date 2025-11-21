from rest_framework.routers import SimpleRouter

from trade_network.apps import TradeNetworkConfig
from trade_network.views import LinkViewSet, ProductViewSet, SellerViewSet

app_name = TradeNetworkConfig.name

router_products = SimpleRouter()
router_products.register("products", ProductViewSet)

router_sellers = SimpleRouter()
router_sellers.register("sellers", SellerViewSet)

router_links = SimpleRouter()
router_links.register("links", LinkViewSet)

urlpatterns = router_products.urls
urlpatterns += router_sellers.urls
urlpatterns += router_links.urls
