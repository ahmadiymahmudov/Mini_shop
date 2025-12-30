from django.db import models
import users.models as user_wishlist

# models.py
class WishlistItem(models.Model):
    user = models.ForeignKey(user_wishlist.CustomUser, on_delete=models.CASCADE, related_name='wishlist_items')
    product = models.ForeignKey("Products", on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')  # Bir mahsulotni ikki marta qo'shish mumkin emas