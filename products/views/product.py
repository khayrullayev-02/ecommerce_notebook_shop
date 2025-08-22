from django.db import models
from django_filters import rest_framework as django_filters
from rest_framework import filters
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from unicodedata import category
from yaml import serialize

from products.filters import ProductFilter
from products.models import Product
from products.permissions import IsStaffOrReadOnly
from products.serializers import ProductSerializer
#################################
from rest_framework.parsers import MultiPartParser, FormParser

# Mahsulot uchun PAGINATION yozamiz

class CustomPagination(PageNumberPagination):
    page_size = 5

class ProductViewSet(viewsets.ModelViewSet):
    permission_classes = [IsStaffOrReadOnly]  # Staff bo'lganlar toliq crud qila oladi , qolganlar read only
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = CustomPagination
    filter_backends = [django_filters.DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter
    parser_classes = (MultiPartParser, FormParser) # fayl yuklash uchun
    search_fields = ['name', 'description']

#####################################################
    # def get_queryset(self):
    #     category_name = self.request.query_params.get('category', None)
    #     if category_name:
    #         return self.queryset.filter(category__name=category_name)
    #     return self.queryset

#####################################################
    def list(self, request, *args, **kwargs):
        category = request.query_params.get('category', None)
        if category:
            self.queryset = self.queryset.filter(category=category)
        return super().list(request, *args, **kwargs)

# BU mahsulot va unga yaqin mahsulotlarni olish uchun

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        related_products = Product.objects.filter(category=instance.category).exclude(id=instance.id)[:5]
        related_serializers = ProductSerializer(related_products, many=True)
        return Response({
            'product': serializer.data,
            'related_products': related_serializers.data
        })

    @action(detail=False, methods=['get'])
    def top_rated(self, request):
        top_products = Product.objects.annotate(avg_rating=models.Avg('reviews__rating')).order_by('-avg_rating')[:2]
        serializer = ProductSerializer(top_products, many=True)
        return Response(serializer.data)
    @action(detail=True, methods=['get'])
    def average_rating(self, request, pk=None):
        product = self.get_object()
        reviews = product.reviews.all()

        if reviews.count() == 0:
            return Response({"average_rating": "No reviews yet!"})

        avg_rating = sum([review.rating for review in reviews]) / reviews.count()

        return Response({"average_rating":avg_rating})

#####################

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Category, Product

@login_required
def category_list_view(request):
    categories = Category.objects.all()
    # if search_query:
    #     categories = categories.filter(name__icontains=search_query)
    return render(request, 'categories.html', {'categories': categories})

@login_required
def product_list_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    return render(request, 'products.html', {'category': category, 'products': products})


##############
# card uchun view
from django.shortcuts import render
from products.models import Product

def cart_view(request):
    products = Product.objects.all()
    return render(request, 'cart.html', {'products': products})

