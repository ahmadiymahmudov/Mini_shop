from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import mini_shop.models as model


# Create your views here.

from django.contrib import messages

@login_required(login_url="/login")
def add_to_cart(request, product_id):
    #Aniqlash
    user = request.user
    cart = model.Cart.objects.filter(owner=user, is_active=True).last()
    if not cart:
        cart = model.Cart.objects.create(owner=user)
    product = get_object_or_404(model.Products, pk=product_id)
    cart_item, created = model.CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        messages.success(request, "Product cartga qoshildi")
        cart_item.save()
    cart.calculate_total()
    return redirect("/cart")


@login_required
def remove_from_cart(request, product_id):
    product = get_object_or_404(model.Products, id=product_id)
    user = request.user
    cart = model.Cart.objects.filter(owner=user, is_active=True).first()
    if cart:
        cart_item = model.CartItem.objects.filter(cart=cart, product=product).first()
        if cart_item:
            if cart_item.quantity > 1:
                cart_item.quantity -= 1
                cart_item.save()
            else:
                cart_item.delete()
            cart.calculate_total()
    
    return redirect('/cart')

def cart_view(request):
    try:
        cart = model.Cart.objects.get(owner=request.user, is_active=True)
        items = model.CartItem.objects.filter(cart=cart)
        total_sum = sum(item.total_sum for item in items)
    except model.Cart.DoesNotExist:
        items = []
        total_sum = 0

    return render(request, "cart.html", {
        "items": items,
        "total_sum": total_sum
    })


@login_required
def checkout(request):
    return render(request, 'checkout.html')