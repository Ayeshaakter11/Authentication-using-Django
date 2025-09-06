from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from Auth_App.models import CustomUserModel
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages 

# ------------ Authentication -----------

def registerpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        user_type = request.POST.get('user_type')   
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:
            if CustomUserModel.objects.filter(username=username).exists():
                messages.error(request, "Username already taken")
            elif CustomUserModel.objects.filter(email=email).exists():
                messages.error(request, "Email already registered")
            else:
                user = CustomUserModel.objects.create_user(
                    username=username,
                    fullname=fullname,
                    email=email,
                    phone=phone,
                    user_type=user_type,
                    password=password,
                )
                user.save()
                messages.success(request, "Account created successfully! Please login.")
                return redirect('loginpage')
        else:
            messages.error(request, "Passwords do not match")

    return render(request, 'authenticaton/registerpage.html')


def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'authenticaton/loginpage.html')


def logoutpage(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('loginpage')


def change_pass(request):
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        user = request.user

        if user.check_password(current_password) and new_password == confirm_password:
            user.set_password(new_password)
            user.save()
            update_session_auth_hash(request, user)
            return redirect('dashboard')   # in main project it has to redirect to loginpage

        return redirect('change_pass')

    return render(request, 'authenticaton/change_pass.html')


def dashboard(request):
    return render(request, 'authenticaton/dashboard.html')
