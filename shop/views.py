from .serializers import CategorySerializer, CarSerializer
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Car, Category
from .filters import CarFilter
from .pagination import CarPagination
from drf_spectacular.utils import extend_schema, extend_schema_view

@extend_schema_view(
    get=extend_schema(summary="List cars", tags=["cars"]),
    post=extend_schema(summary="Create a car", tags=["cars"]),
)
class CarView(ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    filterset_class = CarFilter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter,]
    search_fields = ["name", "price", "category__name"]
    ordering_fields = ["price", "year", "created_at", "in_stock"]
    ordering = ["-price"]
    filterset_fields = ["category", "price", "year", "in_stock"]
    pagination_class = CarPagination

@extend_schema_view(
    get=extend_schema(summary="Retrieve a car", tags=["cars"]),
    put=extend_schema(summary="Update book", tags=["cars"]),
    patch=extend_schema(summary="Partially update a car", tags=["cars"]),
    delete=extend_schema(summary="Delete a car", tags=["cars"]),
)
class CarListView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

    @extend_schema(description="Return all cars")
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

@extend_schema_view(
    get=extend_schema(summary="List categories", tags=["categories"]),
    post=extend_schema(summary="Create a category", tags=["categories"]),
)
class CategoryView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

@extend_schema_view(
    get=extend_schema(summary="Retrieve a category", tags=["categories"]),
    put=extend_schema(summary="Update a category", tags=["categories"]),
    patch=extend_schema(summary="Partially update a category", tags=["categories"]),
    delete=extend_schema(summary="Delete a category", tags=["categories"]),
)
class CategoryListView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer