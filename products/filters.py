# from django_filters import rest_framework as django_filters # pip install django-filter
# from .models import Product
#
#
# class ProductFilter(django_filters.FilterSet):
#     min_price = django_filters.NumberFilter(field_name="price", lookup_expr='gte')
#     max_price = django_filters.NumberFilter(field_name="price", lookup_expr='lte')
#
#     class Meta:
#         model = Product
#         fields = ['category', 'name', 'max_price']


import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')

    class Meta:
        model = Product
        fields = ['category', 'name', 'price']

