from userauths.models import OtpToken
from django.conf import settings
from django.utils import timezone
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

# this module is for only when a new user is created and when it's not an admin
# triggered before saving User model(post_save)
@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_token(sender, instance, created, **kwargs):
    if created:
        if instance.is_superuser:
            pass
        else:
            OtpToken.objects.create(user=instance, expires_at=timezone.now() + timezone.timedelta(minutes=2))
            instance.is_active = False
            instance.save()
        
        
        # email credentials
        otp = OtpToken.objects.filter(user=instance).last()
        subject = 'تایید حساب'
        message = f"""\
                    سلام {instance.username} عزیز،

                    رمز یک‌بار مصرف شما برای تایید حساب:

                    🔐 {otp.otp_code}

                    این کد فقط به مدت ۲ دقیقه معتبر است. لطفاً هرچه سریع‌تر آن را در وب‌سایت وارد کنید.

                    با احترام،
                    تیم پشتیبانی
                    """
        html_message = f"""
                        <html>
                        <body style="font-family: sans-serif; line-height: 1.7; text-align: center;">
                            <h4>سلام <strong>{instance.username}</strong> عزیز،</h4>

                            <h4>رمز یک‌بار مصرف شما برای تایید حساب:</h4>

                            <h2 style="color: #2c3e50;">🔐 {otp.otp_code}</h2>

                            <h5>این کد فقط به مدت <strong>۲ دقیقه</strong> معتبر است. لطفاً سریعاً آن را وارد کنید.</h5>

                            <hr>
                            <h5 style="color: #888;">با احترام،<br>تیم پشتیبانی</h5>
                        </body>
                        </html>
                        """
        sender = 'arman.m18521852@gmail.com'
        receiver = [instance.email, ]
        
        send_mail(
            subject,
            message,
            sender,
            receiver,
            fail_silently=False,
            html_message=html_message
        )
        
        
        
        
        