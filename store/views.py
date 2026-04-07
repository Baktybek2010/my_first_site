from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, CartItem

# ===== Главная страница =====
def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {'products': products})

# ===== Страница всех продуктов (опционально) =====
def products(request):
    all_products = Product.objects.all()
    return render(request, 'store/products.html', {'products': all_products})

# ===== Корзина =====
@login_required
def cart(request):
    user = request.user
    cart_items = CartItem.objects.filter(user=user)
    total_price = sum([item.quantity * item.product.price for item in cart_items])
    return render(request, 'store/cart.html', {'cart_items': cart_items, 'total_price': total_price})

# ===== Добавление товара в корзину =====
@login_required
def add_to_cart(request, product_id):
    user = request.user
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(user=user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart')

# ===== Регистрация =====
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Пользователь с таким именем уже существует!')
            return redirect('register')
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home')
    return render(request, 'store/register.html')

# ===== Контакт (если нужна) =====
def contact(request):
    return render(request, 'store/contact.html')

# ===== Настройки пользователя (если нужна страница) =====
@login_required
def settings(request):
    return render(request, 'store/settings.html')