from django.urls import path
from .views import product_list

urlpattern=[
    path("",product_list, name="product_list")
]