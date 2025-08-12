from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import Registration_form
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse

def combined_auth_view(request):
    register_form = Registration_form()
    login_form = AuthenticationForm()
    msg = ''

    if request.method == 'POST':
        if 'register' in request.POST:
            register_form = Registration_form(request.POST)
            if register_form.is_valid():
                register_form.save()
                username = register_form.cleaned_data.get('username')
                password = register_form.cleaned_data.get('password1')
                user = authenticate(username=username, password=password)
                login(request, user)
                return redirect('destination')
            else:
                msg = 'Registration failed. Please try again.'
        
        elif 'login' in request.POST:
            login_form = AuthenticationForm(request, data=request.POST)
            if login_form.is_valid():
                username = login_form.cleaned_data.get('username')
                password = login_form.cleaned_data.get('password')
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request, user)
                    return redirect('destination')
                else:
                    msg = 'Invalid credentials.'
            else:
                msg = 'Login failed. Please try again.'

    return render(request, 'Authentication_temp/register_user.html', {
        'register_form': register_form,
        'login_form': login_form,
        'msg': msg
    })

def logout_user(request):
    logout(request)    
    url = reverse('auth_combined') 
    return redirect(f'{url}?form=login')

