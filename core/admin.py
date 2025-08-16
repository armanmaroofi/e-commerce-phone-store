from django.contrib import admin
from core.models import Category, Phone, PhoneImages, PhoneColors, Accessory, AccessoryImages, Carousel
# Register your models here.

class PhoneImagesAdmin(admin.TabularInline):
    model = PhoneImages

class ColorsAdmin(admin.ModelAdmin):
    list_display = ['color_name']

class PhoneAdmin(admin.ModelAdmin):
    inlines = [PhoneImagesAdmin]
    list_display = ['phone_image', 'title', 'price', 'category', 'storage', 'in_stock', 'updated']
    filter_horizontal = ('colors',) # to be able to add colors from phoneadmin panel
    
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title']
    # prepopulated_fields = {'slug' : ('title',)} # auto fill from title

class AccessoryImagesAdmin(admin.TabularInline):
    model = AccessoryImages 

class AccessoryAdmin(admin.ModelAdmin):
    inlines = [AccessoryImagesAdmin]
    list_display = ['accessory_image', 'title', 'price', 'category', 'in_stock', 'updated']
    
class CarouselAdmin(admin.ModelAdmin):
    list_display = ['carousel_image',]

    
admin.site.register(Phone, PhoneAdmin)
admin.site.register(PhoneColors, ColorsAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Accessory, AccessoryAdmin)
admin.site.register(Carousel, CarouselAdmin)