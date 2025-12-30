from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
import mini_shop.models as model

# Create your views here.

from django.contrib import messages

def category(request, category_id):
    category = get_object_or_404(model.Category, id=category_id)
    product = model.Products.objects.filter(category=category)
    category = model.Category.objects.all()
    return render(request, "category.html", {"product":product, "category": category})
