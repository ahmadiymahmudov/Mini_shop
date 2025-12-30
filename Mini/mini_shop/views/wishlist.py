from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import mini_shop.models as model


# Create your views here.

from django.contrib import messages


@login_required
def add_to_wishlist(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(model.Products, id=product_id)
        model.WishlistItem.objects.get_or_create(user=request.user, product=product)
        messages.success(request, "Wishlistga qoshildi")
        return redirect('wishlist')
    return redirect('home')


@login_required
def wishlist(request):
    wishlist_items = model.WishlistItem.objects.filter(user=request.user).select_related('product')
    return render(request, 'loved.html', {'wishlist_items': wishlist_items})