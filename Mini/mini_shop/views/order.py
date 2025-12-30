from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import mini_shop.models as model
from django.db import models


# Create your views here.

from django.contrib import messages

@login_required(login_url="/login")
def create_order(request):
    if request.method == 'POST':
        try:
            cart = model.Cart.objects.get(owner=request.user, is_active=True)
        except:
            return redirect('cart')
        
        cart_items = cart.items.all()
        if not cart_items:
            return redirect('cart')

        order = model.Order.objects.create(user=request.user, total=0, status='new')
        
        total = 0
        for item in cart_items:
            model.OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
            total += item.product.price * item.quantity
        
        order.total = total

        order.save()
        messages.success(request, "Order yaratildi")
        cart.delete()
        cart.save()
        
        return redirect('my_orders')
    
    return redirect('cart')


@login_required(login_url="/login")
def my_orders(request):
    STATUS_CHOICES = [
        ('new', 'Yangi'),
        ('processing', 'Tayyorlanmoqda'),
        ('shipped', 'Yo\'lda'),
        ('delivered', 'Yetkazib berildi'),
        ('cancelled', 'Bekor qilingan'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    def get_status_badge(self):
        badges = {
            'new': 'secondary',
            'processing': 'warning',
            'shipped': 'info',
            'delivered': 'success',
            'cancelled': 'danger',
        }
        return badges.get(self.status, 'secondary')
    orders = request.user.orders.all().order_by('-created_at')
    return render(request, 'orders.html', {'orders': orders})
