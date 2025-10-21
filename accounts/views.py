from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import login, logout
from django import forms
from allauth.account.forms import LoginForm, SignupForm
from allauth.account.views import LogoutView as AllauthLogoutView
from django.contrib import messages  

class CustomSignupForm(SignupForm):
    first_name = forms.CharField(max_length=30, label='Имя', required=True)
    last_name = forms.CharField(max_length=30, label='Фамилия', required=True)

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        if len(args) > 1 and args[1] is not None and hasattr(args[1], 'user'):
            self.request = args[1]
            args = (args[0],)
        super().__init__(*args, **kwargs)

    def save(self, request):
        user = super().save(request)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.save()
        return user

class BaseRegisterView(View):
    template_name = 'account/login.html'

    def get(self, request):
        login_form = LoginForm(None, request)
        register_form = CustomSignupForm(None, request)
        
        if not hasattr(login_form, 'request') or login_form.request is None:
            login_form.request = request
        if not hasattr(register_form, 'request') or register_form.request is None:
            register_form.request = request
        
        context = {
            'login_form': login_form,
            'register_form': register_form,
        }
        
        if request.user.is_authenticated:
            context['is_authenticated'] = True
            context['user'] = request.user
        else:
            context['is_authenticated'] = False
        
        return render(request, self.template_name, context)

    def post(self, request):
        if request.user.is_authenticated:
            logout(request)
            return redirect('list')
        
        if 'password1' in request.POST:  
            register_form = CustomSignupForm(request.POST, request)
            if not hasattr(register_form, 'request') or register_form.request is None:
                register_form.request = request
            
            if register_form.is_valid():
                try:
                    user = register_form.save(request)
                    messages.success(request, 'Регистрация успешна! Проверьте ваш email для подтверждения аккаунта.') 
                    return redirect('account_email_verification_sent')  
                except ValueError as e:
                    if 'email' in str(e).lower():
                        register_form.add_error(None, f'Ошибка регистрации: Email "{str(e)}" уже используется. Выберите другой.')
                    else:
                        register_form.add_error(None, f'Неожиданная ошибка: {str(e)}')
            
           
            login_form = LoginForm(None, request)
            if not hasattr(login_form, 'request') or login_form.request is None:
                login_form.request = request
            context = {
                'login_form': login_form,
                'register_form': register_form,
                'is_authenticated': False,
            }
            return render(request, self.template_name, context)
        
       
        login_form = LoginForm(request.POST, request)
        if not hasattr(login_form, 'request') or login_form.request is None:
            login_form.request = request
        
        if login_form.is_valid():
            user = login_form.user
            if user:
                login(request, user)
                messages.success(request, 'Вход выполнен успешно!')
                return redirect('list')
        
        register_form = CustomSignupForm(None, request)
        if not hasattr(register_form, 'request') or register_form.request is None:
            register_form.request = request
        context = {
            'login_form': login_form,
            'register_form': register_form,
            'is_authenticated': False,
        }
        return render(request, self.template_name, context)


class LogoutView(AllauthLogoutView):
    next_page = 'list'

