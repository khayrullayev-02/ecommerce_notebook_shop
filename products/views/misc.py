from rest_framework import viewsets, filters, permissions
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from products.models import Order
from products.models import Review, Category
from products.permissions import IsOwnerOrReadOnly
from products.serializers import OrderSerializer
from products.serializers import ReviewSerializer, CategorySerializer
#################################

####################################
class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [IsOwnerOrReadOnly] # Bunda mahsulot egasigina crud qiladi qolganlar read only qiladi bu admin emas
    queryset = Order.objects.all()  # barcha order (obyektlarini oladi)
    serializer_class = OrderSerializer # malumotlarni json ga o'zgartiradi yoki aksincha


# Izoh
class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer


 # bu toliq crud amilini tashkillashtirib beradi
class CategoryViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]  # faqat tizimga kirganlar
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']
#################

# search uchun
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from products.models import Category

@login_required
def category_list_view(request):
    search_query = request.GET.get('search', '').strip()  # search parametrini olish
    categories = Category.objects.all()

    if search_query:
        categories = categories.filter(name__icontains=search_query)  # qidiruv

    return render(request, 'categories.html', {
        'categories': categories,
        'search_query': search_query  # inputda qiymat saqlanishi uchun
    })
