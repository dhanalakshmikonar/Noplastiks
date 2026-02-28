from django.shortcuts import render, redirect
from django.contrib.auth import logout, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import CleanUserCreationForm
from django.contrib.auth import login
from .models import Product


# =========================
# HOME PAGE
# =========================
def home(request):
    return render(request, 'home.html')


# =========================
# CATALOG PAGE
# =========================
def catalog(request):
    products = Product.objects.all()
    return render(request, 'catalog.html', {'products': products})


# =========================
# REGISTER
# =========================

def register(request):
    if request.method == 'POST':
        form = CleanUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CleanUserCreationForm()

    return render(request, 'register.html', {'form': form})


# =========================
# LOGOUT
# =========================
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return render(request, 'logout.html')