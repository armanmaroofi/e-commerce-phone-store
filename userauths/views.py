from django.shortcuts import render, redirect
from userauths.forms import UserSignUpForm
from django.contrib import messages
from userauths.models import OtpToken
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.utils import timezone
from django.core.mail import send_mail

# Create your views here.
def sign_up_view(request):
    form = UserSignUpForm()
    if request.method == 'POST':
        form = UserSignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'حساب شما با موفقیت ایجاد شد. رمز یکبار مصرف به ایمیل شما ارسال شد. برای فعال سازی ایمیل، رمز یکبار مصرف را وارد کنید.')
            return redirect('userauth:verify_email', username = request.POST['username'])
    context = {'form' : form}
    return render(request, 'userauths/sign_up.html', context)



def verify_email_view(request, username):
    user = get_user_model().objects.get(username=username)
    user_otp = OtpToken.objects.filter(user=user).last()
    
    if request.method == 'POST':
        if user_otp.otp_code == request.POST['otp_code']:
            # valid token
            if user_otp.expires_at > timezone.now():
                user.is_active = True
                user.save()
                messages.success(request, 'حساب شما با موفقیت فعال شد. میتوانید وارد شوید.')
                return redirect('userauth:sign_in')
            # expired token
            else:
                messages.warning(request, 'رمز شما منقضی شده.')
                return redirect('userauth:verify_email', username = user.username)
            
        # invalid otp code
        else:
            messages.warning(request, 'رمز شما صحیح نمیباشد.')
            return redirect('userauth:verify_email', username = user.username)
    context = {}
    return render(request, 'userauths/verify_email.html', context)



def resend_otp_view(request):
    if request.method == 'POST':
        user_email = request.POST['otp_email']
        
        if get_user_model().objects.filter(email=user_email).exists():
            user = get_user_model().objects.get(email=user_email)
            otp = OtpToken.objects.create(user=user, expires_at = timezone.now() + timezone.timedelta(minutes=2))
            
            # email credentials
            subject = 'تایید حساب'
            message = f"""
                            سلام {user.username}،
                            رمز یکبار مصرف شما : {otp.otp_code}
                            این رمز بعد از 2 دقیقه منقضی خواهد شد.
            """
            html_message = f"""
                        <html>
                        <body style="font-family: sans-serif; line-height: 1.7; text-align: center;">
                            <h4>سلام <strong>{user.username}</strong> عزیز،</h4>

                            <h4>رمز یک‌بار مصرف شما برای تایید حساب:</h4>

                            <h2 style="color: #2c3e50;">🔐 {otp.otp_code}</h2>

                            <h5>این کد فقط به مدت <strong>۲ دقیقه</strong> معتبر است. لطفاً سریعاً آن را وارد کنید.</h5>

                            <hr>
                            <h5 style="color: #888;">با احترام،<br>تیم پشتیبانی</h5>
                        </body>
                        </html>
                        """
            sender = 'arman.m18521852@gmail.com'
            receiver = [user.email, ]
            
            send_mail(
                subject,
                message,
                sender,
                receiver,
                fail_silently=False,
                html_message=html_message
            )
            messages.success(request, 'یک رمز جدید برای شما ایمیل شد.')
            return redirect('userauth:verify_email', username = user.username)
        else:
            messages.warning(request, 'ایمیل یافت نشد، ایمیل صحیح را وارد کنید.')
            return redirect('userauth:resend_otp')
    context = {}
    return render(request, 'userauths/resend_otp.html', context)


def sign_in_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email=email, password=password)
        
        if user is not None:
            login(request, user)
            # messages.success(request, 'با موفقیت وارد شدید.')
            return redirect('core:index')
        else:
            messages.warning(request, 'حساب وجود ندارد یا رمز نادرست است.')
            return redirect('userauth:sign_in')
        
    
    context = {}
    return render(request, 'userauths/sign_in.html', context)


def sign_out(request):
    logout(request)
    return redirect('core:index')