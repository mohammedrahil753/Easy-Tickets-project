from django.contrib import admin
from .models import user, ContactMessage, Bus, Train, Flight

@admin.register(user)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email')
    search_fields = ('name', 'email')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'category', 'subject', 'status', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('name', 'email', 'subject', 'message')

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('id', 'bus_number', 'operator', 'route', 'departure', 'fare', 'seats', 'bus_type')
    list_filter = ('bus_type', 'operator')
    search_fields = ('bus_number', 'operator', 'route')

@admin.register(Train)
class TrainAdmin(admin.ModelAdmin):
    list_display = ('id', 'train_number', 'train_name', 'route', 'departure', 'fare', 'seats', 'class_type')
    list_filter = ('class_type', 'train_name')
    search_fields = ('train_number', 'train_name', 'route')

@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ('id', 'flight_number', 'airline', 'route', 'departure', 'fare', 'seats', 'class_type', 'check_in', 'cabin')
    list_filter = ('airline', 'class_type')
    search_fields = ('flight_number', 'airline', 'route')
