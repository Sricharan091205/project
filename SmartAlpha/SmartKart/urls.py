from django.urls import path
from . import views

app_name = 'SmartKart'

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('shop/', views.shop, name='shop'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    
    # Cart and checkout
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('update-cart/<int:cart_id>/', views.update_cart, name='update_cart'),
    path('remove-from-cart/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order-confirmation/<uuid:order_id>/', views.order_confirmation, name='order_confirmation'),
    
    # User account
    path('account/', views.account, name='account'),
    path('my-orders/', views.my_orders, name='my_orders'),
    path('order/<uuid:order_id>/', views.order_detail, name='order_detail'),
    
    # Appointments
    path('appointments/', views.appointments, name='appointments'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('cancel-appointment/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    
    # Contact
    path('contact/', views.contact, name='contact'),
]
