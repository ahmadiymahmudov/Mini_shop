from rest_framework.decorators import api_view
from rest_framework.response import Response
import mini_shop.models as models
from rest_framework import status
import api.serializer as sr
from django.shortcuts import get_object_or_404



@api_view(["POST"])
def category_create(request):
    serializer = sr.CategorySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def category_list(request):
    categroys = models.Category.objects.all()
    serializer = sr.CategorySerializer(categroys, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(["POST"])
def product_create(request):
    serializer = sr.ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def product_list(request):
    products = models.Products.objects.all()
    serializer = sr.ProductSerializer(products, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def product_detail(request, product_id):
    product = get_object_or_404(models.Products, id=product_id)
    serializer = sr.ProductSerializer(product, data=request.data)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
def wishlist_create(request, product_id):
    product = get_object_or_404(models.Products, id=product_id)
    models.WishlistItem.objects.get_or_create(user=request.user, product=product)
    serilizer = sr.WishlistSerializer(product, data=request.data)
    return Response(serilizer.data, status=status.HTTP_200_OK)

@api_view(["GET"])
def wishlist(request):
    wishlist_items = models.WishlistItem.objects.filter(user=request.user).select_related('product')
    serializer = sr.WishlistSerializer(wishlist_items, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)



@api_view(["POST"])
def cart_create(request, product_id):
    user = request.user
    cart, created = models.Cart.objects.get_or_create(owner=user, is_active=True)
    product = get_object_or_404(models.Products, pk=product_id)
    cart_item, created = models.CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    cart.calculate_total()
    serilizer = sr.CartSerializer(cart, many=True)
    return Response(serilizer.data, status=status.HTTP_200_OK)

    
@api_view(["GET"])
def cart_view(request):
    try:
        cart = models.Cart.objects.get(owner=request.user, is_active=True)
        items = models.CartItem.objects.filter(cart=cart)
        total_sum = sum(item.total_sum for item in items)
        serializer = sr.CartItemSerializer(items, many=True)
        Response({"items":serializer.data, "total_sum":total_sum}, status=status.HTTP_200_OK)
    except models.Cart.DoesNotExist:
        items = []
        total_sum = 0
        Response({"items":items, "total_sum":total_sum}, status=status.HTTP_200_OK)


@api_view(["DELETE"])
def remove_from_cart(request, product_id):
    product = get_object_or_404(models.Products, id=product_id)
    user = request.user
    cart = models.Cart.objects.filter(owner=user, is_active=True).first()
    if cart:
        cart_item = models.CartItem.objects.filter(cart=cart, product=product).first()
        if cart_item:
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
                messege = "Miqdor 1 ga kamaydi"
            else:
                cart_item.delete()
                messege = "Product Ochirildi"
            cart.calculate_total()
    return Response({"messege":messege, "total_sum":cart.total_sum_price})


@api_view(["POST"])
def create_order(request):
    user = request.user
    cart = models.Cart.objects.get(owner=user, is_active=True)  
    cart_items = cart.items.all()
    if not cart_items:
        return Response({"Savat bosh"}, status=status.HTTP_400_BAD_REQUEST)
    order = models.Order.objects.create(user=request.user, total=0, status='new')
        
    total = 0
    for item in cart_items:
        models.OrderItem.objects.create(
            user=user,
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
            )
        total += item.product.price * item.quantity
        
    order.total = total

    order.save()
    messege = "Order Yaratildi"
    cart.delete()
    cart.save()
    serializer = sr.OrderSerializer(order, many=True)
    return Response(serializer.data, {"message":messege},status=status.HTTP_201_CREATED)

@api_view(["GET"])
def my_orders(request):
    orders = request.user.orders.all()
    serializer = sr.OrderItemSerializer(orders)
    return Response(serializer.data, status=status.HTTP_200_OK)
    