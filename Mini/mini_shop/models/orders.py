from django.db import models
from users.models import CustomUser
from mini_shop.models.product import Products
from django.urls import reverse


ORDER_STATUS_CHOICES = [
    ('new', 'Yangi'),
    ('processing', 'Qayta ishlanmoqda'),
    ('shipped', 'Yetkazib berildi'),
    ('cancelled', 'Bekor qilingan'),
]

class Order(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=ORDER_STATUS_CHOICES, default='new')
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"Buyurtma NO - {self.id} — {self.user.username}"

    def get_absolute_url(self):
        return reverse('order_detail', args=[self.id])


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"

    def get_total_price(self):
        return self.quantity * self.price