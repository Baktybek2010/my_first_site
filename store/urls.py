from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),  # страница всех товаров
    path('register/', views.register, name='register'),
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('contact/', views.contact, name='contact'),  # страница контакта
    path('settings/', views.settings, name='settings'),  # страница настроек
    path('login/', auth_views.LoginView.as_view(template_name='store/login.html'), name='login'),
]