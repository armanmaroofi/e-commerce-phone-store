from django.urls import path
from . import views

app_name = 'core'
# ''/
urlpatterns = [
    path('home/', views.index, name='index'),
    # product list (category)
    path('products/', views.product_list_view, name='product_list'),
    path('category/<cid>/', views.category_product_list_view, name='category_product_list'),
    # single product
    path('product/<pid>/', views.single_product_view, name='single_product'),
    # search
    path('search/', views.search_view, name='search'),
    # banner
    path('banner/<id>/', views.banner_products_view, name='banner'),
    # about us
    path('about_us/', views.about_us_view, name='about_us')
]