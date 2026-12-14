from django.contrib import admin
from .models import Category, Car, Image

admin.site.site_header = "Car selling shop"
admin.site.site_title = "Admin page of the shop"
admin.site.index_title = "Stock management"

class ImageInline(admin.TabularInline):
    model = Image
    extra = 1

@admin.action(description="Remove from stock")
def make_unavailable(modeladmin, request, queryset):
    count = queryset.update(in_stock=False)
    modeladmin.message_user(request, f"From sale removed {count} car(s)")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_filter = ("created_at",)
    list_display = ("name", "created_at")
    list_per_page = 5

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_filter = ("category", "price", "year", "created_at", "in_stock")
    list_display = ("category", "name", "description", "price", "year", "created_at", "in_stock")
    search_fields = ("category", "name", "price", "year")
    list_editable = ("name", "price", "year")
    list_per_page = 20
    inlines = [ImageInline]
    actions = [make_unavailable]