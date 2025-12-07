
from django_filters import rest_framework as filters
from .models import Hotel


class HotelFilter(filters.FilterSet):
    min_price = filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = filters.NumberFilter(field_name='price', lookup_expr='lte')
    region = filters.CharFilter(field_name='region__name', lookup_expr='icontains')
    name = filters.CharFilter(field_name='name', lookup_expr='icontains')

    class Meta:
        model = Hotel
        fields = ['region', 'name', 'min_price', 'max_price']
