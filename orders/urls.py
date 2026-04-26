from django.urls import path

from orders.views import (
    OrderDetailAPIView,
    OrderListCreateAPIView,
    OrderStatsAPIView
)

urlpatterns = [
    path("", OrderListCreateAPIView.as_view(), name="order-list-create"), # GET api/orders, POST api/orders
    path("stats", OrderStatsAPIView.as_view(), name="order-stats"), # GET api/orders/stats
    path("<int:pk>/", OrderDetailAPIView.as_view(), name="order-detail") # GET api/orders/{int}
]