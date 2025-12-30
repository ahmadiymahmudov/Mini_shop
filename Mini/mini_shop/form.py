from django import forms

import mini_shop.models.product as product

class ProductForm(forms.ModelForm):
    class Meta:
        model = product.Products
        fields = "__all__"