from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
    path('contact-messages/', views.contact_messages, name='contact_messages'),
    path('users-list/', views.user_list, name='users_list'),
    path('users-list/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('users-list/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('admin-reviews/', views.user_reviews, name='user_reviews'),
    path('admin-reviews/delete/<int:review_id>/', views.delete_review, name='delete_review'),
    path('bookings/bus/', views.bus_bookings, name='admin_bus_bookings'),
    path('bookings/train/', views.train_bookings, name='admin_train_bookings'),
    path('bookings/flight/', views.flight_bookings, name='admin_flight_bookings'),
    path('bookings/delete/<int:booking_id>/', views.delete_booking, name='admin_delete_booking'),
    path('bookings/update-status/<int:booking_id>/', views.update_booking_status, name='admin_update_booking_status'),
]
