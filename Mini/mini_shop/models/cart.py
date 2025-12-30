from django.db import models

import users.models as user_models


class Cart(models.Model):
    owner = models.ForeignKey(user_models.CustomUser, on_delete=models.CASCADE, related_name="carts")
    is_active = models.BooleanField(default=True)
    added_at = models.DateTimeField(auto_now_add=True)
    total_sum_price = models.DecimalField(max_digits=16, decimal_places=2, default=0.0)

    def calculate_total(self):
        items = self.items.all()
        total = 0
        for i in items:
            total += i.total_sum
        self.total_sum_price = total
        self.save()

    def __str__(self):
        return f"{self.owner}"

    class Meta:
        ordering = ("-added_at",)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey("Products", on_delete=models.SET_NULL, related_name="cart_items", null=True)
    price = models.DecimalField(max_digits=16, decimal_places=2)
    quantity = models.DecimalField(max_digits=16, decimal_places=2, default=1)
    total_sum = models.DecimalField(max_digits=16, decimal_places=2)

    def save(
            self,
            force_insert=False,
            force_update=False,
            using=None,
            update_fields=None,
    ):
        self.price = self.product.price
        self.total_sum = self.quantity * self.price
        super().save()
