from django.urls import path
from .views import CarView, CarListView, CategoryView, CategoryListView

urlpatterns = [
    path("categories/", CarView.as_view()),
    path("categories/<int:pk>/", CarListView.as_view()),
    path("cars/", CategoryView.as_view()),
    path("cars/<int:pk>/", CategoryListView.as_view()),
]