from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.forms import AuthenticationForm
from .models import *
from .forms import *



# -------- -------------Dashboard---------------------------


def DashboardPage(request):

    return render(request, 'pages/dashboard.html')



# -------- -------------Authentication---------------------------

def RegisterPage(request):
    if request.method == 'POST':
        form=RegisterForm(request.POST)
        if form.is_valid:
            form.save()
            messages.success(request, 'User Creation Successfull. Please Login')
            return redirect('login')
    
    else:
        form=RegisterForm()
    cont={'form':form}
    return render(request, 'auth/register.html', cont)



def LoginPage(request):
    if request.method == 'POST':
        form= AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request, user)
            messages.success(request, f"welcome back, {user.username}!!")
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid Username or Password')
    else:
        form = AuthenticationForm()

    cont={'form':form}
    return render(request, 'auth/login.html', cont)



def LogoutPage(request):
    logout(request)
    messages.info(request, 'You are logged out')
    return redirect('dashboard')





# -------- -------------Profile---------------------------


def ProfilePage(request):
    if request.user.user_type == 'admin':
        
        try:
            data = AdminModel.objects.get(user=request.user)
        except AdminModel.DoesNotExist:
            data = None 
        
            
    else: 
        try:
            data = CustomerModel.objects.get(user=request.user)
        except CustomerModel.DoesNotExist:
            data = None
    cont={'data':data}
    return render(request, 'pages/profile.html', cont)

def Adminpage(request):
    if request.method == 'POST':
        form= AdminForm(request.POST)
        if form.is_valid():
            profile=form.save(commit=False)
            profile.user=request.user
            profile.save()
            messages.success(request, 'Profile Updated')
            return redirect('profile')
    else:
        form=AdminForm()
    cont={'form': form}
    return render(request, 'pages/admin.html', cont)


def customerPage(request):
    if request.method == 'POST':
        form= CustomerForm(request.POST)
        if form.is_valid():
            profile=form.save(commit=False)
            profile.user=request.user            
            profile.save()
            messages.success(request, 'Profile Updated')
            return redirect('profile')
    else:
        form=CustomerForm()
    cont={'form': form}
    return render(request, 'pages/customer.html', cont)




# -------- -------------Category---------------------------



def CategoryPage(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            cate = form.save(commit=False)
            cate.name= cate.name.lower()
            if CategoryModel.objects.filter(name__iexact = cate.name).exists():
                messages.error(request, 'Already Exists, Try another')
                return redirect('category')

        cate.save()
        messages.success(request, 'Added Successfully')
        return redirect('category')
    
    else:
        form= CategoryForm()
    count=CategoryModel.objects.all().count()
    cont={'form': form, 'data':CategoryModel.objects.all(), 'count':count}
    return render(request, 'pages/category.html', cont)

def CategoryDeletePage(request,id):
    CategoryModel.objects.get(id=id).delete()
    messages.info(request, 'Category deleted!')
    return redirect('category')




# -------- -------------Products---------------------------



def ProductPage(request):
    data = ProductModel.objects.all()
    form = None

  
    if request.user.user_type == 'admin' or request.user.is_staff or request.user.is_superuser:
        if request.method == 'POST':
            form = ProductForm(request.POST, request.FILES)
            if form.is_valid():
                product = form.save(commit=False)
                product.admin = request.user
                product.save()
                messages.success(request, 'Product Added Successfully')
                return redirect('product')
        else:
            form = ProductForm()

  
    elif request.method == 'POST':
        messages.error(request, 'You do not have permission to add products!')
        return redirect('product')

    
    cont = {'form': form, 'data': data}
    return render(request, 'pages/product.html', cont)



def ProductDeletePage(request,id):
    ProductModel.objects.get(id=id).delete()
    messages.info(request, 'Product deleted!')
    return redirect('product')









# Create your views here.
