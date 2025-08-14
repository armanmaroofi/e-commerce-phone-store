from core.models import Category

def category_context_processor(request):
    # only parent categories
    categories = Category.objects.filter(parent__isnull=True)
    return {'categories' : categories}