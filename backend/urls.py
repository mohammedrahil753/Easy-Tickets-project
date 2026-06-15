from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
    path('contact-messages/', views.contact_messages, name='contact_messages'),
    path('contact-messages/update-status/<int:message_id>/', views.update_contact_message_status, name='update_contact_message_status'),
    path('contact-messages/delete/<int:message_id>/', views.delete_contact_message, name='delete_contact_message'),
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

    # Bus management
    path('buses/',                      views.admin_buses,         name='admin_buses'),
    path('buses/add/',                  views.admin_add_bus,       name='admin_add_bus'),
    path('buses/edit/<int:pk>/',        views.admin_edit_bus,      name='admin_edit_bus'),
    path('buses/delete/<int:pk>/',      views.admin_delete_bus,    name='admin_delete_bus'),

    # Train management
    path('trains/',                     views.admin_trains,        name='admin_trains'),
    path('trains/add/',                 views.admin_add_train,     name='admin_add_train'),
    path('trains/edit/<int:pk>/',       views.admin_edit_train,    name='admin_edit_train'),
    path('trains/delete/<int:pk>/',     views.admin_delete_train,  name='admin_delete_train'),

    # Flight management
    path('flights/',                    views.admin_flights,       name='admin_flights'),
    path('flights/add/',                views.admin_add_flight,    name='admin_add_flight'),
    path('flights/edit/<int:pk>/',      views.admin_edit_flight,   name='admin_edit_flight'),
    path('flights/delete/<int:pk>/',    views.admin_delete_flight, name='admin_delete_flight'),
]
