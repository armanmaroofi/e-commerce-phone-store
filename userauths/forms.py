from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
# from userauths.models import User

class UserSignUpForm(UserCreationForm):
    email = forms.CharField(label = 'ایمیل', widget=forms.EmailInput(attrs={'placeholder':'name@example.com',
                                                                            'class' : 'form-control',
                                                                            'id': 'floatingEmail',
                                                                        }))
    username = forms.CharField(label = 'نام کاربری', widget=forms.TextInput(attrs={'placeholder':'نام کاربری',
                                                                                    'class' : 'form-control',
                                                                                    'id' : 'floatingUsername'
                                                                                    
                                                                                }))
    password1 = forms.CharField(label = 'رمز عبور', widget=forms.PasswordInput(attrs={'placeholder':'رمز عبور',
                                                                                      'class' : 'form-control',
                                                                                      'id' : 'floatingPassword1'
                                                                                    }))
    password2 = forms.CharField(label = 'تایید رمز عبور', widget=forms.PasswordInput(attrs={'placeholder':'تایید رمز عبور',
                                                                                            'class' : 'form-control',
                                                                                            'id' : 'floatingPassword2'
                                                                                        }))

    class Meta:
        model = get_user_model()
        fields = ['email', 'username', 'password1', 'password2']
    
# from userauths.models import User
# o = User.objects.get(id=11)
# o.delete()
# from userauths.models import User
# o = User.objects.get(id=13)
# o.is_staff = 1
# o.save()