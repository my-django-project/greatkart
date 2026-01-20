from greatkart.filters import filters
from .models import Product

def search_filter(request):
    return {
        'filters': filters(
            request.GET,
            queryset=Product.objects.none()
        )
    }