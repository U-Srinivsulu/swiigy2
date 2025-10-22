from django.urls import path
from . import views



urlpatterns = [
    path('', views.home, name='home'),       
    path('home/', views.home, name='home'),   
    path("login/", views.login_view, name="login"),
    path('bakery/',views.bakery, name='bakery'),
    path('waffle/',views.waffle, name='waffle'),
    path('help/',views.help, name='help'),
    path('biriyani/', views.biriyani, name='biriyani'),
    path('Noodles/',views.noodles, name='noodles'),
    path("products/", views.products_view, name="products"),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path("products/", views.products_view, name="products"),
    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.cart_view, name="cart"),
    path("remove-from-cart/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("address/", views.address_view, name="address"),
    path("order-confirmed/", views.order_confirmed_view, name="order_confirmed"),
]

