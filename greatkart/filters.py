import django_filters
from django.db.models import Q
from store.models import Product

class filters(django_filters.FilterSet):
    q = django_filters.CharFilter(method='filter_by_all')
    
    class Meta:
        model  = Product
        fields = ['q']
        
    def filter_by_all(self,queryset,name,value):
        return queryset.filter(
            Q(product_name__icontains=value) |
            Q(category__category_name__icontains=value)
        )