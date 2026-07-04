from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    user_type =[
        ('admin','admin'),
        ('customer', 'customer')
    ]

    user_type=models.CharField(max_length=50, choices=user_type, null=True)

    def __str__(self):
        return f"{self.username}-{self.user_type}"




class AdminModel(models.Model):
    user=models.OneToOneField(UserModel, on_delete=models.CASCADE)
    store_name=models.CharField(max_length=120, null=True, unique=True)
    description= models.TextField(null=True, blank=True)
    address = models.CharField(max_length=400, null=True)
    phone = models.CharField(max_length=20, null=True)
    time = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.user.username


class CustomerModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    address = models.CharField(max_length=400, null=True)
    phone = models.CharField(max_length=20, null=True)
    time = models.DateTimeField(auto_now=True, null=True)

    def __str__(self):
        return self.user.username





class CategoryModel(models.Model):
    name=models.CharField(max_length=120, null=True, unique=True)
    description= models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class ProductModel(models.Model):
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE, null=True)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=200)
    price = models.FloatField(null=True)
    description = models.TextField(blank=True, null=True)
    stock = models.IntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name

# Create your models here.
