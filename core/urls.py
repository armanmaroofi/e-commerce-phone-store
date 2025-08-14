from django.urls import path
from . import views

app_name = 'core'
# ''/
urlpatterns = [
    path('home/', views.index, name='index'),
    path('products/<str:ptype>/', views.product_list_view, name='product_list')
]