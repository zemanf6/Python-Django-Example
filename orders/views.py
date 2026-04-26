from rest_framework.generics import ListCreateAPIView, RetrieveAPIView
from rest_framework.response import Response
from rest_framework.views import APIView

from orders.models import Order
from orders.serializers import OrderSerializer


class OrderListCreateAPIView(ListCreateAPIView):
    queryset = Order.objects.select_related("product").all()
    serializer_class = OrderSerializer


class OrderDetailAPIView(RetrieveAPIView):
    queryset = Order.objects.select_related("product").all()
    serializer_class = OrderSerializer


class OrderStatsAPIView(APIView):
    def get(self, request):
        return Response({
            "orders_count": Order.objects.count(),
        })
