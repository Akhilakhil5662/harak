from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path("",views.index,name='index'),
    path("checkout/",views.checkout,name='checkout'),
    path("contact/",views.contact,name='contact'),
    path("cart/",views.cart,name='cart'),
    path("shop/",views.shop,name='shop'),
    path("login/",views.login,name='login'),
    path("signup/",views.signup,name='signup'),
    path("about/",views.about,name='about'),
    path("help/",views.help,name='help'),
     path("product_add/",views.product_add,name='product_add'),
]