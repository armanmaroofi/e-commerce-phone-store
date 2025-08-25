from django.contrib import admin
from core.models import Category, Product, ProductImages ,PhoneColors, Carousel, Banner

# Register your models here.

class ProductImagesAdmin(admin.TabularInline):
    model = ProductImages

class ColorsAdmin(admin.ModelAdmin):
    list_display = ['color_name']

class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImagesAdmin]
    list_display = ['product_image', 'title', 'price', 'category', 'storage', 'in_stock', 'updated']
    filter_horizontal = ('colors',) # to be able to add colors from phoneadmin panel
    
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title']
    
class CarouselAdmin(admin.ModelAdmin):
    list_display = ['carousel_image',]
    
class BannerAdmin(admin.ModelAdmin):
    list_display = ('banner_image',)
    filter_horizontal = ('products',)  # adds a nice multi-select widget

    
admin.site.register(Product, ProductAdmin)
admin.site.register(PhoneColors, ColorsAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Carousel, CarouselAdmin)
admin.site.register(Banner, BannerAdmin)