from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Car(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="cars"
    )
    name = models.CharField(max_length=200)
    description = models.TextField("Full explanation for the car")
    price = models.PositiveIntegerField("price in dollars, whole dollars")
    year = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    in_stock = models.BooleanField("Is this car available?",default=False)

    def __str__(self):
        return self.name

class Image(models.Model):
    LABELS = [
        ("front", "front side"),
        ("back", "back side"),
        ("inside", "inside"),
        ("baggage", "baggage")
    ]
    Car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name="images"
    )

    labels = models.CharField(max_length=30, choices=LABELS)
    image = models.ImageField(upload_to="cars/")