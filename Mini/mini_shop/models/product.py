from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("name",)

class Products(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey("Category", on_delete=models.SET_NULL,related_name="products", null=True)
    image = models.ImageField(upload_to="media/")
    price = models.DecimalField(max_digits=15, decimal_places=2)
    is_available = models.BooleanField(default=True)
    about = models.TextField()
    quality_checking = models.BooleanField(default=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("-added_at",)
