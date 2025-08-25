from core.models import Category, Product
from django.db.models import Min, Max

def category_context_processor(request):
    # ﷼
    product_min_max = Product.objects.aggregate(min_price=Min('price'), max_price=Max('price'))

    categories = Category.objects.filter(parent__isnull=True)
    
    search_query = request.GET.get('q', '')
    return {
        'categories' : categories,
        'product_min_max' : product_min_max,
        'search_query' : search_query,
    }