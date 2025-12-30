from django.urls import path

import mini_shop.views as views

cart = [
    path("cart/", views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
]

order = [
    path("my-orders/", views.my_orders, name='my_orders'),
    path('order/add', views.create_order, name='add_order'),
]

wishlist = [
    path("wishlist/", views.wishlist, name='wishlist'),
    path('wishlist/add/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
]

urlpatterns = [
    path("", views.product_list, name='home'), 
    path('checkout/', views.checkout, name='checkout'), 
    path("add/product", views.add_product, name="add_product"),
    path("product/detail/<int:product_id>", views.product_detail, name="product_detail"),
    path("category/<int:category_id>", views.category, name="category"),
]

urlpatterns += cart + order + wishlist