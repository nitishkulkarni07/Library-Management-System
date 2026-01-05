from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import admin
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

# Create your views here.

from .models import reader
def home(request):
    return render(request,"home.html",context={"current_tab":"home"})

def readers(request):
    return render(request,"readers.html",context={"current_tab":"readers"})

def shop(request):
    return HttpResponse("Welcome to shopping")

def save(request):
    student_name = request.POST['student_name']
    return render(request,"welcome.html",context={'student_name':student_name})

def readers_tab(request):
    readers = reader.objects.all()
    return render(request,"readers.html",context={"current_tab":"readers",'readers':readers})

def readers(request):
    readers = reader.objects.all()
    return render(request, 'readers.html', {'readers': readers})

def add_reader(request):
    if request.method == "POST":
        reader.objects.create(
            reader_name=request.POST.get('reader_name'),
            reader_contact=request.POST.get('reader_contact'),
            reference_id=request.POST.get('reference_id'),
            reader_address=request.POST.get('address'),
            active=True
        )
    return redirect('readers')

from django.shortcuts import render, redirect
from .models import Book

def book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        year = request.POST.get('year')

        Book.objects.create(
            title=title,
            author=author,
            year=year
        )
        return redirect('book')

    books = Book.objects.all()
    return render(request, 'book.html', {'books': books})

def delete_book(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('book')

def add_to_cart(request, id):
    cart = request.session.get('cart', [])
    if id not in cart:
        cart.append(id)
    request.session['cart'] = cart
    return redirect('book')


def view_cart(request):
    cart = request.session.get('cart', [])
    books = Book.objects.filter(id__in=cart)
    return render(request, 'cart.html', {'books': books})


def remove_from_cart(request, id):
    cart = request.session.get('cart', [])
    if id in cart:
        cart.remove(id)
    request.session['cart'] = cart
    return redirect('view_cart')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')   # or 'readers'
        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            return render(request, 'register.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        return redirect('login')

    return render(request, 'register.html')