from django.contrib import admin
from core.models import Category, Phone, PhoneImages, PhoneColors
# Register your models here.

class PhoneImagesAdmin(admin.TabularInline):
    model = PhoneImages

# class PhoneColorsAdmin(admin.TabularInline):
#     model = PhoneColors

class ColorsAdmin(admin.ModelAdmin):
    list_display = ['color_name']

class PhoneAdmin(admin.ModelAdmin):
    inlines = [PhoneImagesAdmin]
    list_display = ['phone_image', 'title', 'price', 'storage', 'in_stock', 'updated']
    filter_horizontal = ('colors',) # to be able to add colors from phoneadmin panel
    
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title']
    
admin.site.register(Phone, PhoneAdmin)
admin.site.register(PhoneColors, ColorsAdmin)
# admin.site.register(PhoneImages, PhoneImagesAdmin)
admin.site.register(Category, CategoryAdmin)