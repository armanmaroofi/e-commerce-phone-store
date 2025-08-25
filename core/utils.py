# from django.db.models import Q
# from .models import Product, Category

# def build_base_queryset(request):
#     """
#     Recreate the queryset for the products the user is *currently seeing*
#     based on GET params: ptype, cat (can be repeated), q (search), order.
#     """
#     qs = Product.objects.all()

#     # 1) ptype (phone/accessory/all)
#     ptype = request.GET.get('ptype')
#     if ptype:
#         qs = qs.filter(ptype=ptype)

#     # 2) category(s) by cid (support ?cat=a&cat=b)
#     cat_cids = request.GET.getlist('cat')
#     if cat_cids:
#         base_cats = Category.objects.filter(cid__in=cat_cids)
#         # include children (one level). Change to recursive if you need deeper.
#         cat_ids = list(base_cats.values_list('id', flat=True))
#         child_ids = list(Category.objects.filter(parent__in=base_cats).values_list('id', flat=True))
#         cat_ids += child_ids
#         qs = qs.filter(category_id__in=cat_ids)

#     # 3) search query
#     query = request.GET.get('q')
#     if query:
#         qs = Product.objects.filter(title__icontains = query, description__icontains = query)
#     # 4) ordering (optional; validate allowed values in production)
#     order = request.GET.get('order')  # e.g. '-id', 'price', 'price'
#     if order:
#         qs = qs.order_by(order)
#     else:
#         qs = qs.order_by('-id')

#     return qs
