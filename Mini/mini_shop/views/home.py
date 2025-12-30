from django.shortcuts import render,redirect, get_object_or_404
import mini_shop.form as forms
from django.contrib.auth.decorators import login_required
import mini_shop.models as product
from django.contrib import messages




# Create your views here.

from django.contrib import messages

#----------------------------------------product------------------------------------------------------------------------------

def add_product(request):
    if request.method == "POST":
        form = forms.ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Tabriklayman!")
            return redirect("/")
        else:
            messages.error(request, "Forma xato toldirilgan")
            return render(request, "add_product.html", {"form": form})

    form = forms.ProductForm()
    return render(request, "add_product.html", {"form": form})


def product_list(request):
    products_list = product.Products.objects.all()
    category = product.Category.objects.all()
    print(category)
    search = request.GET.get("search")
    if search:
        products_list = products_list.filter(name__icontains=search)
    return render(request, "home.html", {"products_list":products_list, "category":category})