from django.contrib import admin
from .models import Booking, Transaction, Review, ContactRequest, FrontendUser

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_type', 'title', 'pnr', 'traveler', 'departure', 'fare', 'status', 'created_at')
    list_filter = ('booking_type', 'status', 'created_at')
    search_fields = ('title', 'pnr', 'traveler')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('booking', 'payment_method', 'transaction_id', 'amount', 'status', 'created_at')
    list_filter = ('payment_method', 'status', 'created_at')
    search_fields = ('transaction_id', 'booking__pnr', 'booking__traveler')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'route', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('name', 'route', 'review_text')

@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'category', 'subject', 'ticket_id', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'email', 'subject', 'ticket_id', 'message')

@admin.register(FrontendUser)
class FrontendUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'mobile', 'created_at')
    search_fields = ('name', 'email', 'mobile')
    list_filter = ('created_at',)

