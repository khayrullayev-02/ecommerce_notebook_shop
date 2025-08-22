from django.contrib import admin
from products.models import Order, Product, Category
from .models import User
# CustomUser modelini Django admin interfeysiga qo'shadi , shunda crud uchun admin panelda forma hozil boladi
admin.site.register(User)
