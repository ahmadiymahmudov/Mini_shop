from django.contrib import admin

import mini_shop.models as models


# Register your models here.


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    list_display = ("id", "name")
    list_display_links = ("id", "name")


@admin.register(models.Products)
class ProductAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    list_display_links = ("id", "name")
    list_filter = ("category", "added_at")
    list_display = ("id", "name", "category", "added_at")

@admin.register(models.Cart)
class CartAdmin(admin.ModelAdmin):
    ...

@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    ...

@admin.register(models.OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    ...


@admin.register(models.CartItem)
class CartItemAdmin(admin.ModelAdmin):
    ...


@admin.register(models.WishlistItem)
class WishlistAdmin(admin.ModelAdmin):
    list_filter = ("added_at",)
    list_display_links = ("id", "user")
    list_display = ("id", "user", "product", "added_at")