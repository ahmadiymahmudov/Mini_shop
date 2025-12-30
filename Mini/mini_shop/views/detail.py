from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
import mini_shop.models as model


# Create your views here.

from django.contrib import messages

def product_detail(request, product_id):
    product = get_object_or_404(model.Products, id=product_id)
    related_products = model.Products.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, 'detail.html', {
        'product': product,
        'related_products': related_products
    })
