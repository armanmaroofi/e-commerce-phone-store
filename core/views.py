from django.shortcuts import render
from core.models import Category, Phone, PhoneImages, PhoneColors, Accessory, AccessoryImages, Carousel

# Create your views here.
def index(request):
    phones = Phone.objects.all().order_by('-id')
    accessories = Accessory.objects.all().order_by('-id')
    carousel_images = Carousel.objects.all().order_by('-id')
    
    context = {
        'phones' : phones,
        'accessories' : accessories,
        'carousel_images' : carousel_images,
    }
    return render(request, 'core/index.html', context)

def product_list_view(request, ptype):
    if ptype == 'phone':
        products = Phone.objects.all().order_by('-id')
    elif ptype == 'accessory':
        products = Accessory.objects.all().order_by('-id')
    else:
        products = []
        title = 'یافت نشد'
    
    context = {
        'products' : products
    }
    return render(request, 'core/products_list.html', context)

def category_list_view(request):
    categories = Category.objects.all()
    
    context = {
        'categories' : categories,
    }
    
# recursive funnction to find all children in all layers but i commented this function because my app only has two layers of categories 
# def get_all_children(category): # گوشی دست دوم
#     children = list(category.children.all())
#     for child in category.children.all():
#         children += get_all_children(child)
#     return children

def category_product_list_view(request, cid, ptype):
    category = Category.objects.get(cid=cid)
    
    categories = [category] + list(category.children.all())
    category_ids = [c.id for c in categories]

    if ptype == 'phone':
        products = Phone.objects.filter(category_id__in=category_ids)
    elif ptype == 'accessory':
        products = Accessory.objects.filter(category_id__in=category_ids)
    else:
        products = []
        
    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'core/category_product_list.html', context)
    
    