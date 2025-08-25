from django.shortcuts import render, get_object_or_404
from core.models import Category, Product, Carousel, Banner

# Create your views here.
def index(request):
    phones = Product.objects.filter(ptype = 'phone').order_by('-id')
    accessories = Product.objects.filter(ptype = 'accessory').order_by('-id')
    carousel_images = Carousel.objects.all().order_by('-id')
    banners = Banner.objects.all().order_by('-id')
    
    context = {
        'phones' : phones,
        'accessories' : accessories,
        'carousel_images' : carousel_images,
        'banners' : banners,
    }
    return render(request, 'core/index.html', context)


def banner_products_view(request, id):
    banner = Banner.objects.get(id=id)
    banner_products = banner.products.all()
    
    context = {
        'products' : banner_products,
    }
    return render(request, 'core/banner_products.html', context)


def product_list_view(request):
    products = Product.objects.all().order_by('-id')
    
    # price filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    cid = request.GET.get('cid', 'all')
    
    if cid != 'all':
        category = Category.objects.get(cid=cid)
        categories = [category] + list(category.children.all())
        category_ids = [c.id for c in categories]
        products = Product.objects.filter(category_id__in=category_ids)
    else:
        products = Product.objects.all()
    
    if min_price is not None:
        products = products.filter(price__gte=min_price)
    if max_price is not None:
        products = products.filter(price__lte=max_price)
    # end of price filter
    
    # other filters
    only_in_stock = request.GET.get('only_in_stock')
    if only_in_stock:
        products = products.filter(in_stock = True)
    
    ram_filter = request.GET.get('ram_filter')
    if ram_filter:
        products = products.filter(ram = ram_filter)
    
    storage_filter = request.GET.get('storage_filter')
    if storage_filter:
        products = products.filter(storage = storage_filter)

    battery_filter = request.GET.get('battery_filter')
    if battery_filter:
        products = products.filter(battery_health__gte = battery_filter)
    
    sort = request.GET.get('sort', 'newest')
    if sort == 'highest_price':
        products = products.order_by('-price')
    elif sort == 'lowest_price':
        products = products.order_by('price')
    elif sort == 'newest':
        products = products.order_by('-date')
    elif sort == 'oldest':
        products = products.order_by('date')
    # end of other filters
    
    context = {
        'products' : products,
        'only_in_stock' : only_in_stock,
        'ram_filter' : ram_filter,
        'storage_filter' : storage_filter,
        'battery_filter' : battery_filter,
        'sort' : sort,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'core/products_list.html', context)

    
# recursive funnction to find all children in all layers but i commented this function because my app only has two layers of categories 
# def get_all_children(category): # گوشی دست دوم
#     children = list(category.children.all())
#     for child in category.children.all():
#         children += get_all_children(child)
#     return children

def category_product_list_view(request, cid):
    category = Category.objects.get(cid=cid)
    # getting children and ids of the category
    categories = [category] + list(category.children.all())
    category_ids = [c.id for c in categories]

    products = Product.objects.filter(category_id__in=category_ids)
    
    # filter by price
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')    
    
    if min_price is not None:
        products = products.filter(price__gte=min_price)
    if max_price is not None:
        products = products.filter(price__lte=max_price)
    # end of filter by price
    
    # other filters
    only_in_stock = request.GET.get('only_in_stock')
    if only_in_stock:
        products = products.filter(in_stock = True)
    
    ram_filter = request.GET.get('ram_filter')
    if ram_filter:
        products = products.filter(ram = ram_filter)
    
    storage_filter = request.GET.get('storage_filter')
    if storage_filter:
        products = products.filter(storage = storage_filter)

    battery_filter = request.GET.get('battery_filter')
    if battery_filter:
        products = products.filter(battery_health__gte = battery_filter)
    
    sort = request.GET.get('sort', 'newest')
    if sort == 'highest_price':
        products = products.order_by('-price')
    elif sort == 'lowest_price':
        products = products.order_by('price')
    elif sort == 'newest':
        products = products.order_by('-date')
    elif sort == 'oldest':
        products = products.order_by('date')
    # end of other filters
        
    context = {
        'category': category,
        'products': products,
        'only_in_stock' : only_in_stock,
        'ram_filter' : ram_filter,
        'storage_filter' : storage_filter,
        'battery_filter' : battery_filter,
        'sort' : sort,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'core/category_product_list.html', context)
    


def single_product_view(request, pid): 
    product = get_object_or_404(Product, pid=pid)
    
    p_images = product.extra_images.all()

    context = {
        'product' : product,
        'p_images' : p_images,
    }
    
    return render(request, 'core/single_product.html', context)


def search_view(request):
    query = request.GET.get('q', '')
    products = Product.objects.filter(title__icontains = query, description__icontains = query)

    only_in_stock = request.GET.get('only_in_stock')
    if only_in_stock:
        products = products.filter(in_stock = True)
    
    context = {
        'products' : products,
        'query' : query,
        'only_in_stock' : only_in_stock,
    }
    return render(request, 'core/searched_products.html', context)


def about_us_view(request):
    context = {
        
    }
    return render(request, 'core/about_us.html', context)




