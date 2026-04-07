from django.db import models
from django.contrib.auth.models import User

# Категории товаров
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# Товары
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    in_stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

# Элемент корзины
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # привязка к пользователю
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        return self.quantity * self.product.price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"