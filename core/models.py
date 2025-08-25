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
    

class PhoneColors(models.Model):
    color_name = models.CharField(max_length=40)
    
    def __str__(self):
        return self.color_name
    class Meta:
        verbose_name_plural = 'Phone Colors'


PTYPE_CHOICE = (
    ('phone', 'Phone'),
    ('accessory', 'Accessory'),
)

class Product(models.Model):
    pid = ShortUUIDField(unique=True, length=10, max_length=20, alphabet='abcdefgh12345')
    
    ptype = models.CharField(max_length=20, choices=PTYPE_CHOICE)
    title = models.CharField(max_length=100, default='Product')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    description = models.TextField(null=True, blank=True, default='this is products description')
    
    price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='20000')
    old_price = models.IntegerField(validators=[MaxValueValidator(1000000000)], default='30000')

    image = ResizedImageField(size=[800, 800], quality=75, upload_to="product_photos/", force_format='WEBP')
    in_stock = models.BooleanField(default=True)

    # phones can have multiple colors, and each color can belong to multiple phones
    colors = models.ManyToManyField(PhoneColors, help_text="Only for phones", related_name='phones', null=True, blank=True)
    
    date = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    sku = ShortUUIDField(unique=True, length=4, max_length=10, prefix='sku', alphabet='1234567890')
    
    # only phone fields
    storage = models.PositiveIntegerField(
        help_text="Storage in GB",
        validators=[MinValueValidator(1)],
        null=True, blank=True,
    )

    ram = models.PositiveIntegerField(
        help_text="RAM in GB",
        validators=[MinValueValidator(1)],
        null=True, blank=True,
    )

    battery_health = models.PositiveIntegerField(
        help_text="Battery health percentage",
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        null=True, blank=True,
    )
    
    display_size = models.DecimalField(
        max_digits=3,  # e.g., 6.9 → 2 digits + 1 decimal
        decimal_places=1,
        validators=[MinValueValidator(1.0), MaxValueValidator(10.0)],
        help_text="Screen size in inches",
        null=True, blank=True,
    )
    
    class Meta:
        verbose_name_plural = 'Products'

    def product_image(self):
        return mark_safe('<img src="%s" width="50" height="50"/>' % (self.image.url))
    
    def __str__(self):
        return self.title
    
    def get_percentage(self):
        new_price = (self.price / self.old_price) * 100
        return 100 - new_price



# multiple images
class ProductImages(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='extra_images')
    image = ResizedImageField(size=[800, 800], quality=75, upload_to="product_photos/", force_format='WEBP')

    class Meta:
        verbose_name_plural = 'Product Images'


class Carousel(models.Model):
    image = ResizedImageField(size=[1280, 720], quality=100, upload_to='carousel_photos/', force_format='WEBP')

    class Meta:
        verbose_name_plural = 'Carousel Images'

    def carousel_image(self):
        return mark_safe('<img src="%s" width="50" height="50"/>' % (self.image.url))


class Banner(models.Model):
    image = ResizedImageField(size=[1200, 900], quality=75, upload_to="banner_photos/", force_format='WEBP')
    products = models.ManyToManyField(Product, help_text="Choose the products for this banner", related_name='banners')
    
    class Meta:
        verbose_name_plural = 'Banner Images'

    def banner_image(self):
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