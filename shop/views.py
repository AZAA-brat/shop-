from .serializers import CategorySerializer, CarSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Car, Category
from .filters import CarFilter
from .pagination import CarPagination

class CarView(ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

class CarListView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    filterset_class = CarFilter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter,]
    search_fields = ["name", "price", "category__name"]
    ordering_fields = ["price", "year", "created_at", "is_stock"]
    pagination_class = CarPagination

class CategoryView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class CategoryListView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer