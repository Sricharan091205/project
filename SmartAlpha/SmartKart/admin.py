from django.contrib import admin
from django.utils.html import format_html
from .models import (
    Category, Product, ProductImage, Order, OrderItem, 
    Appointment, Contact, Cart
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['name']

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'is_primary', 'order']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'category', 'current_price', 'stock_quantity', 
        'is_active', 'is_featured', 'is_on_sale'
    ]
    list_filter = [
        'category', 'is_active', 'is_featured', 'size', 'color', 
        'fabric', 'created_at'
    ]
    search_fields = ['name', 'description', 'website_description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'category', 'description', 'website_description')
        }),
        ('Pricing', {
            'fields': ('price', 'sale_price')
        }),
        ('Attributes', {
            'fields': ('size', 'color', 'fabric')
        }),
        ('Inventory', {
            'fields': ('stock_quantity', 'is_active', 'is_featured')
        }),
    )
    ordering = ['-created_at']

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['price']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'user', 'status', 'total_amount', 'created_at'
    ]
    list_filter = ['status', 'created_at']
    search_fields = ['id', 'user__username', 'user__email']
    inlines = [OrderItemInline]
    readonly_fields = ['id', 'created_at', 'updated_at']
    fieldsets = (
        ('Order Information', {
            'fields': ('id', 'user', 'status', 'total_amount')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone')
        }),
        ('Addresses', {
            'fields': ('shipping_address', 'billing_address')
        }),
        ('Additional Information', {
            'fields': ('notes', 'created_at', 'updated_at')
        }),
    )
    ordering = ['-created_at']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'appointment_type', 'location', 'scheduled_date', 
        'scheduled_time', 'duration', 'is_confirmed'
    ]
    list_filter = [
        'appointment_type', 'location', 'is_confirmed', 'scheduled_date'
    ]
    search_fields = ['user__username', 'user__email', 'notes']
    readonly_fields = ['created_at']
    ordering = ['scheduled_date', 'scheduled_time']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'email', 'subject', 'is_read', 'created_at'
    ]
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    ordering = ['-created_at']
    
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected contacts as read"
    
    actions = [mark_as_read]

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = [
        'user', 'product', 'quantity', 'total_price', 'created_at'
    ]
    list_filter = ['created_at']
    search_fields = ['user__username', 'product__name']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']

# Register models
admin.site.site_header = "SmartKart Administration"
admin.site.site_title = "SmartKart Admin"
admin.site.index_title = "Welcome to SmartKart Administration"
