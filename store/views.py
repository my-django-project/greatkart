from django.shortcuts import render,get_object_or_404
from .models import Product,Category,Variation
from carts.models import CartItem
from carts.views import _cart_id
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger
from greatkart.filters import filters

def store(request,category_slug=None):
    category = None
    products = None
    if category_slug is not None:
        category = get_object_or_404(Category,slug=category_slug)
        products = Product.objects.filter(category=category,is_available=True)
        paginator = Paginator(products, 1)
        page = request.GET.get('page')
        paged_products = paginator.get_page(page)
    else:
        products = Product.objects.all().filter(is_available=True)
        paginator = Paginator(products, 3)
        page = request.GET.get('page')
        paged_products = paginator.get_page(page)
    context={
        'products':paged_products
    }
    return render(request,'store/store.html',context)

def product_detail(request,category_slug,product_slug):
    try:
        single_product = Product.objects.get(category__slug=category_slug,slug=product_slug)
        in_cart = CartItem.objects.filter(cart__cart_id = _cart_id(request),product = single_product).exists()
        
    except Exception as e:
        raise e
    context = {
        'single_product':single_product,
        'in_cart':in_cart,
        
    }
    print("single_product==>,",single_product.images.url)
    return render(request,'store/product_detail.html',context)


def search(request):
    qs = Product.objects.all()
    product_filter = filters(request.GET,queryset=qs)
    # print("pord==>",product_filter)
    filtered_qs  = product_filter.qs
    paginator = Paginator(filtered_qs,6)
    # print("paginator==>",paginator)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    # print("page_obj==>",page_obj)
    context={
        'products':page_obj,
        # 'filters':product_filter
    }
    return render(request,'store/store.html',context)