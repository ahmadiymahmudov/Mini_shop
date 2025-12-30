from django.urls import path
import api.views as views

category = [
    path("category/create", views.category_create),
    path("category/list", views.category_list)
]

wishlist = [
    path("wishlist/create", views.wishlist_create),
    path("wishlist", views.wishlist)
]

cart = [
    path("cart/create", views.cart_create),
    path("cart/list", views.cart_view),
    path("cart/delete_item", views.remove_from_cart)
]

urlpatterns = [
    path("product/create", views.product_create),
    path("products/list/", views.product_list),
    path("product/detail/<int:product_id>", views.product_detail)
]
urlpatterns += category + wishlist + cart