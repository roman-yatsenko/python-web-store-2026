from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from shop.models import Product

from .cart import Cart
from .forms import CartAddProductForm


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product, quantity=cd['quantity'],
                 override_quantity=cd['override'])
    return redirect("cart:cart_detail")

@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart:cart_detail")

def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        update_quantity_form = CartAddProductForm(
            initial={
                'quantity': item['quantity'],
                'override': True,
            }
        )
        update_quantity_form.fields['quantity'].widget = forms.NumberInput(
            attrs={
                'class': 'input has-text-centered',
                'min': 1,
                'max': 20,
                'step': 1,
                'style': 'width: 4rem',
            }
        )
        item['update_quantity_form'] = update_quantity_form
    return render(request, "cart/detail.html", {'cart': cart})
