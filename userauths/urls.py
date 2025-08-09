from django.urls import path
from . import views

urlpatterns = [
    path('sign_up/', views.sign_up_view, name='sign_up'),
    path('sign_in/', views.sign_in_view, name='sign_in'),
    path('verify_email/<slug:username>/', views.verify_email_view, name='verify_email'),
    path('resend_otp/', views.resend_otp_view, name='resend_otp'),
]