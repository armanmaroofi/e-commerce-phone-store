from django.db import models
from shortuuid.django_fields import ShortUUIDField
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils.html import mark_safe
from django_resized import ResizedImageField

# Create your models here.

class Category(models.Model):
    cid = ShortUUIDField(unique=True, length=10, max_length=20, prefix='cat', alphabet='abcdefgh12345') # catacegh1325
    title = models.CharField(max_length=100, verbose_name='نام دسته بندی')
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children')
    ptype = models.CharField(max_length=20, choices=(('phone','Phone'), ('accessory','Accessory')), null=True)

    # slug = models.SlugField(unique=True, allow_unicode=True, null=False)  # for URLs
    class Meta:
        verbose_name_plural = 'Categories'
        
    def __str__(self):
        return self.title
    
    
    
class Tags(models.Model):
    pass
    
    

class PhoneColors(models.Model):
    color_name = models.CharField(max_length=40)
    
    def __str__(self):
        return self.color_name
    class Meta:
        verbose_name_plural = 'Phone Colors'

   
class Phone(models.Model):
    pid = ShortUUIDField(unique=True, length=10, max_length=20, alphabet='abcdefgh12345')
    
    title = models.CharField(max_length=100, default='Phone')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    description = models.TextField(null=True, blank=True, default='this is products description')
    
    price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='20000')
    old_price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='30000')
    # (help_text='Main image', upload_to='phone_photos/', default='phone.jpg')
    image = ResizedImageField(size=[800, 800], quality=75, upload_to="phone_photos/", force_format='WEBP')
    in_stock = models.BooleanField(default=True)

    # phones can have multiple colors, and each color can belong to multiple phones
    colors = models.ManyToManyField(PhoneColors, related_name='phones', blank=True)
    
    tags = models.ForeignKey(Tags, on_delete=models.SET_NULL, null=True, blank=True)

    storage = models.PositiveIntegerField(
        help_text="Storage in GB",
        validators=[MinValueValidator(1)]
    )

    ram = models.PositiveIntegerField(
        help_text="RAM in GB",
        validators=[MinValueValidator(1)]
    )

    battery_health = models.PositiveIntegerField(
        help_text="Battery health percentage",
        validators=[MinValueValidator(1), MaxValueValidator(100)]
    )
    
    display_size = models.DecimalField(
        max_digits=3,  # e.g., 6.9 → 2 digits + 1 decimal
        decimal_places=1,
        validators=[MinValueValidator(1.0), MaxValueValidator(10.0)],
        help_text="Screen size in inches"
    )
    
    date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    sku = ShortUUIDField(unique=True, length=4, max_length=10, prefix='sku', alphabet='1234567890')
    
    class Meta:
        verbose_name_plural = 'Phones'

    def phone_image(self):
        return mark_safe('<img src="%s" width="50" height="50"/>' % (self.image.url))
    
    def __str__(self):
        return self.title
    
    def get_percentage(self):
        new_price = (self.price / self.old_price) * 100
        return 100 - new_price



# multiple images
class PhoneImages(models.Model):
    phone = models.ForeignKey(Phone, on_delete=models.CASCADE, related_name='extra_images')
    # image = models.ImageField(upload_to='phone_photos/')
    image = ResizedImageField(size=[800, 800], quality=75, upload_to="phone_photos/", force_format='WEBP')

    class Meta:
        verbose_name_plural = 'Phone Images'



class Accessory(models.Model):
    pid = ShortUUIDField(unique=True, length=10, max_length=20, alphabet='abcdefgh12345')
    
    title = models.CharField(max_length=100, default='Accessory')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    description = models.TextField(null=True, blank=True, default='this is products description')
    
    price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='100000')
    old_price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='120000')
    
    # image = models.ImageField(help_text='Main image', upload_to='accessory_photos/', default='phone.jpg')
    image = ResizedImageField(size=[800, 800], quality=75, upload_to="accessory_photos/", force_format='WEBP')

    in_stock = models.BooleanField(default=True)
    
    tags = models.ForeignKey(Tags, on_delete=models.SET_NULL, null=True, blank=True)
    
    date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    sku = ShortUUIDField(unique=True, length=4, max_length=10, prefix='sku', alphabet='1234567890')
    
    class Meta:
        verbose_name_plural = 'Accessories'

    def accessory_image(self):
        return mark_safe('<img src="%s" width="50" height="50"/>' % (self.image.url))
    
    def __str__(self):
        return self.title
    
    def get_percentage(self):
        new_price = (self.price / self.old_price) * 100
        return 100 - new_price
    

class AccessoryImages(models.Model):
    accessory = models.ForeignKey(Accessory, on_delete=models.CASCADE, related_name='extra_accessory_images')
    # image = models.ImageField(upload_to='accessory_photos/')
    image = ResizedImageField(size=[800, 800], quality=75, upload_to="accessory_photos/", force_format='WEBP')
    
    class Meta:
        verbose_name_plural = 'Accessory Images'


class Carousel(models.Model):
    image = ResizedImageField(size=[1280, 720], quality=100, upload_to='carousel_photos/', force_format='WEBP')

    class Meta:
        verbose_name_plural = 'Carousel Images'

    def carousel_image(self):
        return mark_safe('<img src="%s" width="50" height="50"/>' % (self.image.url))

# model structures for cart, cart items and product review 
# STATUS_CHOICE = (
#     ('process', 'درحال پردازش'),
#     ('shiped', 'ارسال شده'),
#     ('delivered', 'دریافت شده')
# )

# class CartOrder(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE,)
#     price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='20000')
#     paid_status = models.BooleanField(default=False)
#     order_date = models.DateTimeField(auto_now_add=True)
#     product_status = models.CharField(choices=STATUS_CHOICE, max_length=30, default='processing')

#     class Meta:
#         verbose_name_plural = 'Cart Order'
    
    
# class CartOrderItems(models.Model):
#     order = models.ForeignKey(CartOrder, on_delete=models.CASCADE)
#     product_status = models.CharField(max_length=200)
#     item = models.CharField(max_length=200)
#     image = models.CharField(max_length=200)
#     quntity = models.IntegerField()
#     price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='20000')
#     total = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='20000')

#     class Meta:
#         verbose_name_plural = 'Cart Order Items'
        
#     def order_image(self):
#         return mark_safe('<img src="media/%s" width="50" height="50"/>' % (self.image))
    
    

# RATING = (
#     (1, '★☆☆☆☆'),
#     (2, '★★☆☆☆'),
#     (3, '★★★☆☆'),
#     (4, '★★★★☆'),
#     (5, '★★★★★'),
# )
# class ProductReview(models.Model):
#     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
#     product = models.ForeignKey(Phone, on_delete=models.CASCADE, null=True)
#     review = models.TextField()
#     rating = models.IntegerField(choices=RATING, default=None)
#     date = models.DateTimeField(auto_now_add=True)

#     class Meta:
#         verbose_name_plural = 'Product Reviews'
    
#     def __str__(self):
#         return self.product.title

#     def get_rating(self):
#         return self.rating