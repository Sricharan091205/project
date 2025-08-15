from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from django.views.decorators.http import require_POST
from django.utils import timezone
from datetime import datetime, timedelta
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import (
    Category, Product, ProductImage, Order, OrderItem, 
    Appointment, Contact, Cart
)
from .forms import ContactForm, AppointmentForm

def home(request):
    """Home page with hero section and featured products"""
    featured_products = Product.objects.filter(
        is_active=True, 
        is_featured=True
    )[:8]
    
    categories = Category.objects.filter(is_active=True)[:6]
    
    # Get 4 images for the mosaic gallery
    gallery_images = [
        {
            'alt': 'Rolled colorful fabrics',
            'url': '/static/images/gallery/fabrics.jpg'
        },
        {
            'alt': 'Light blue shirt close-up',
            'url': '/static/images/gallery/blue-shirt.jpg'
        },
        {
            'alt': 'Menswear flatlay with plaid scarf and brogues',
            'url': '/static/images/gallery/menswear.jpg'
        },
        {
            'alt': 'Striped and floral womenswear fabrics',
            'url': '/static/images/gallery/womenswear.jpg'
        }
    ]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'gallery_images': gallery_images,
    }
    return render(request, 'SmartKart/home.html', context)

def shop(request):
    """Shop page with filters and product grid"""
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.filter(is_active=True)
    
    # Filtering
    category_slug = request.GET.get('category')
    if category_slug:
        products = products.filter(category__slug=category_slug)
    
    size = request.GET.get('size')
    if size:
        products = products.filter(size=size)
    
    color = request.GET.get('color')
    if color:
        products = products.filter(color=color)
    
    fabric = request.GET.get('fabric')
    if fabric:
        products = products.filter(fabric=fabric)
    
    # Price range filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Search
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__name__icontains=search_query)
        )
    
    # Sorting
    sort_by = request.GET.get('sort', 'name')
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('name')
    
    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'sizes': Product.SIZES,
        'colors': Product.COLORS,
        'fabrics': Product.FABRICS,
        'filters': {
            'category': category_slug,
            'size': size,
            'color': color,
            'fabric': fabric,
            'min_price': min_price,
            'max_price': max_price,
            'search': search_query,
            'sort': sort_by,
        }
    }
    return render(request, 'SmartKart/shop.html', context)

def product_detail(request, slug):
    """Product detail page"""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    return render(request, 'SmartKart/product_detail.html', context)

@login_required
def cart(request):
    """Shopping cart page"""
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.total_price for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'SmartKart/cart.html', context)

@login_required
@require_POST
def add_to_cart(request, product_id):
    """Add product to cart"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    quantity = int(request.POST.get('quantity', 1))
    
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': quantity}
    )
    
    if not created:
        cart_item.quantity += quantity
        cart_item.save()
    
    messages.success(request, f'{product.name} added to cart!')
    return redirect('SmartKart:cart')

@login_required
@require_POST
def update_cart(request, cart_id):
    """Update cart item quantity"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()
    
    return JsonResponse({'success': True})

@login_required
@require_POST
def remove_from_cart(request, cart_id):
    """Remove item from cart"""
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('SmartKart:cart')

@login_required
def checkout(request):
    """Checkout page"""
    cart_items = Cart.objects.filter(user=request.user)
    
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty!')
        return redirect('SmartKart:shop')
    
    total = sum(item.total_price for item in cart_items)
    
    if request.method == 'POST':
        # Process checkout
        shipping_address = request.POST.get('shipping_address')
        billing_address = request.POST.get('billing_address')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        notes = request.POST.get('notes', '')
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            shipping_address=shipping_address,
            billing_address=billing_address,
            phone=phone,
            email=email,
            notes=notes
        )
        
        # Create order items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.current_price
            )
        
        # Clear cart
        cart_items.delete()
        
        messages.success(request, f'Order placed successfully! Order ID: {order.id}')
        return redirect('SmartKart:order_confirmation', order_id=order.id)
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'SmartKart/checkout.html', context)

@login_required
def order_confirmation(request, order_id):
    """Order confirmation page"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'SmartKart/order_confirmation.html', {'order': order})

@login_required
def my_orders(request):
    """User's order history"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(orders, 10)  # Show 10 orders per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'SmartKart/my_orders.html', {'orders': page_obj})

@login_required
def order_detail(request, order_id):
    """Order detail page"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'SmartKart/order_detail.html', {'order': order})

def appointments(request):
    """Appointments page"""
    if request.method == 'POST' and request.user.is_authenticated:
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('SmartKart:appointments')
    else:
        form = AppointmentForm()
    
    # Get available time slots (example)
    available_slots = []
    today = timezone.now().date()
    for i in range(7):  # Next 7 days
        date = today + timedelta(days=i)
        for hour in range(9, 17):  # 9 AM to 5 PM
            available_slots.append({
                'date': date,
                'time': f'{hour:02d}:00',
                'available': True
            })
    
    context = {
        'form': form,
        'available_slots': available_slots,
    }
    return render(request, 'SmartKart/appointments.html', context)

@login_required
def my_appointments(request):
    """User's appointment history"""
    appointments = Appointment.objects.filter(user=request.user).order_by('-scheduled_date')
    
    # Pagination
    paginator = Paginator(appointments, 10)  # Show 10 appointments per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'SmartKart/my_appointments.html', {'appointments': page_obj})

def contact(request):
    """Contact page"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            messages.success(request, 'Thank you for your message! We\'ll get back to you soon.')
            return redirect('SmartKart:contact')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
    }
    return render(request, 'SmartKart/contact.html', context)

@login_required
def account(request):
    """User account dashboard"""
    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    recent_appointments = Appointment.objects.filter(user=request.user).order_by('-scheduled_date')[:5]
    
    # Get counts for stats
    orders_count = Order.objects.filter(user=request.user).count()
    appointments_count = Appointment.objects.filter(user=request.user).count()
    wishlist_count = 0  # Placeholder for future wishlist feature
    
    context = {
        'recent_orders': recent_orders,
        'recent_appointments': recent_appointments,
        'orders_count': orders_count,
        'appointments_count': appointments_count,
        'wishlist_count': wishlist_count,
    }
    return render(request, 'SmartKart/account.html', context)

def register(request):
    """User registration"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to SmartKart.')
            return redirect('SmartKart:home')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})

@login_required
@require_POST
def cancel_appointment(request, appointment_id):
    """Cancel an appointment"""
    appointment = get_object_or_404(Appointment, id=appointment_id, user=request.user)
    
    if appointment.status == 'pending':
        appointment.status = 'cancelled'
        appointment.save()
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'success': False, 'error': 'Cannot cancel this appointment'})
