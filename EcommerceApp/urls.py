from django.urls import path
from .views import *

urlpatterns = [
    path('', DashboardPage, name='dashboard'),


    path('register/', RegisterPage, name='register'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),


    path('profile/', ProfilePage, name='profile'),
    path('admin-profile/', Adminpage, name='admin'),
    path('customer/', customerPage, name='customer'),

    path('category/', CategoryPage, name='category'),
    path('category_Del/<str:id>/', CategoryDeletePage, name='delcategory'),


    path('product/', ProductPage, name='product'),
    path('del-product/<str:id>/', ProductDeletePage, name='delproduct'),
]