from django.urls import  path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('bus/', views.bus, name='bus'),
    path('train/', views.train, name='train'),
    path('flight/', views.flight, name='flight'),
    path('searchbus/', views.searchbus, name='searchbus'),
    path('searchtrain/', views.searchtrain, name='searchtrain'),
    path('searchflight/', views.searchflight, name='searchflight'),
    path('signin/', views.signin, name='signin'),
    path('bookings/', views.bookings, name='bookings'),
    path('contact/', views.contact, name='contact'),
    path('reviews/', views.reviews, name='reviews'),
    path('proceedtobookbus/', views.proceedtobookbus, name='proceedtobookbus'),
    path('proceedtobooktrain/', views.proceedtobooktrain, name='proceedtobooktrain'),
    path('bookflight/', views.bookflight, name='bookflight'),
    path('forgottenpassword/', views.forgottenpassword, name='forgottenpassword'),
    path('termsandcondition/', views.termsandcondition, name='termsandcondition'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('privecypolicy/', views.privecypolicy, name='privecypolicy'),
    path('cancelbooking/', views.cancelbooking, name='cancelbooking'),
    path('card/', views.card, name='card'),
    path('netbanking/', views.netbanking, name='netbanking'),
    path('upi/', views.upi, name='upi'),
    path('frontend-logout/', views.frontend_logout, name='frontend_logout'),
]
