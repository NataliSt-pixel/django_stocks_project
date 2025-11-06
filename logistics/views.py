from rest_framework import viewsets
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import Product, Stock
from .serializers import ProductSerializer, StockSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    filter_backends = [SearchFilter]
    search_fields = ['title', 'description']

    def get_queryset(self):
        queryset = Product.objects.all()
        search = self.request.query_params.get('search', None)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        return queryset


class StockViewSet(viewsets.ModelViewSet):
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['products']

    def get_queryset(self):
        queryset = Stock.objects.all()
        product_id = self.request.query_params.get('products', None)
        search = self.request.query_params.get('search', None)

        if product_id:
            queryset = queryset.filter(products__id=product_id)

        if search:
            queryset = queryset.filter(
                Q(products__title__icontains=search) |
                Q(products__description__icontains=search)
            ).distinct()

        return queryset