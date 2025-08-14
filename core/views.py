from django.shortcuts import render
from core.models import Category, Phone, PhoneImages, PhoneColors, Accessory, AccessoryImages

# Create your views here.
def index(request):
    phones = Phone.objects.all().order_by('-id')
    accessories = Accessory.objects.all().order_by('-id')
    
    context = {
        'phones' : phones,
        'accessories' : accessories,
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
    
    
    
    
    



'''
{% for cat in main_categories %}
<li>
    <a href="#" class="text-black">
        <i class="bi bi-phone"></i> {{ cat.title }}
        {% if cat.children.exists %}<i class="bi bi-arrow-down"></i>{% endif %}
    </a>
    
    {% if cat.children.exists %}
    <ul class="border border-1 border-dark rounded mt-3 ps-1 pt-1 pb-2 bg-light">
        {% for child in cat.children.all %}
            {% if child.children.exists %}
                <li>
                    <a class="text-black" href="#">{{ child.title }} &raquo;</a>
                    <ul class="border border-1 border-dark rounded ps-1 pt-1 pb-2 bg-light">
                        {% for subchild in child.children.all %}
                            <li><a class="text-black" href="#">{{ subchild.title }}</a></li>
                        {% endfor %}
                    </ul>
                </li>
            {% else %}
                <li><a class="text-black" href="#">{{ child.title }}</a></li>
            {% endif %}
        {% endfor %}
    </ul>
    {% endif %}
</li>
{% endfor %}

'''