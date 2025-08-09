from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.core.validators import RegexValidator
import secrets
# from django.core.exceptions import ValidationError

# Create your models here.

# def phone_validator(value):
#     pattern = r'^(?:\+98|0)?9\d{9}$'
#     if not re.match(pattern, value):
#         raise ValidationError('شماره موبایل با فرمت صحیح وارد نشده.')
slug_username_validator = RegexValidator(
    regex=r'^[-a-zA-Z0-9_]+$',
    message="فقط حروف، اعداد، خط تیره و زیرخط مجازند ."
)
class User(AbstractUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=20, unique=False, validators=[slug_username_validator])
    # phone_number = models.CharField(max_length=20,
    #                                 validators=[phone_validator],
    #                                 blank=True,
    #                                 null=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    def __str__(self):
        return self.email
    
class OtpToken(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='otps')
    otp_code = models.CharField(max_length=6, default=secrets.token_hex(3))
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.user.username
