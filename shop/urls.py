from django.urls import path
from .views import CarView, CarListView, CategoryView, CategoryListView

urlpatterns = [
    path("categories/", CategoryView.as_view()),
    path("categories/<int:pk>/", CategoryListView.as_view()),
    path("cars/", CarView.as_view()),
    path("cars/<int:pk>/", CarListView.as_view()),
]