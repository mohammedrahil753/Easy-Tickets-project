from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.management import call_command
from .models import user, ContactMessage
from frontend.models import FrontendUser, Review, Booking

# Create your views here.
def register(request):
    if request.method =="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        if user.objects.filter(name=name).exists():
         return render(request,"register.html",{"error":'username already exicts'})
        user.objects.create(
         name=name,
         email=email,
         password=password
    )
        return render(request,"login.html",{'msg':'succsesfully registerd'})
    return render(request,"register.html")
def login(request):
      if request.method =="POST":
         name=request.POST.get('name')
         password=request.POST.get('password')
         try:
            users=user.objects.get(name=name,password=password)
            request.session['user_id']=users.id
            request.session['user_name']=users.name
            request.session['user_email']=users.email
            return redirect('dashboard')
         except user.DoesNotExist:
            return render(request,'login.html',{'error':'Invalid username or password'})
      return render(request,'login.html')

def dashboard(request):
    if 'user_id' not in request.session:
        return redirect('login')
    users = request.session.get('user_name')
    return render(request, 'dashboard.html', {'user': users, 'user_name': users})

def logout(request):
    request.session.flush()
    return redirect('login')

def contact_messages(request):
    if 'user_id' not in request.session:
        return redirect('login')
    messages = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'contact_messages.html', {'messages': messages, 'user_name': request.session.get('user_name')})

def user_list(request):
    if 'user_id' not in request.session:
        return redirect('login')
    
    # Run migrations dynamically to create the table if it doesn't exist yet
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass
        
    search_query = request.GET.get('search', '')
    if search_query:
        users = FrontendUser.objects.filter(
            Q(name__icontains=search_query) | 
            Q(email__icontains=search_query) |
            Q(mobile__icontains=search_query)
        ).order_by('id')
    else:
        users = FrontendUser.objects.all().order_by('id')
        
    return render(request, 'user_list.html', {
        'users': users,
        'search_query': search_query,
        'user_name': request.session.get('user_name')
    })

def edit_user(request, user_id):
    if 'user_id' not in request.session:
        return redirect('login')
    
    try:
        u = FrontendUser.objects.get(id=user_id)
    except FrontendUser.DoesNotExist:
        return redirect('users_list')
        
    if request.method == "POST":
        u.name = request.POST.get('name', '').strip()
        u.email = request.POST.get('email', '').strip()
        u.mobile = request.POST.get('mobile', '').strip()
        u.password = request.POST.get('password', '').strip()
        
        if u.name and u.email and u.mobile and u.password:
            u.save()
            return redirect('users_list')
        else:
            error = "All fields are required."
            return render(request, 'edit.html', {
                'u': u,
                'error': error,
                'user_name': request.session.get('user_name')
            })
            
    return render(request, 'edit.html', {
        'u': u,
        'user_name': request.session.get('user_name')
    })

def delete_user(request, user_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        try:
            u = FrontendUser.objects.get(id=user_id)
            u.delete()
        except FrontendUser.DoesNotExist:
            pass
            
    return redirect('users_list')

def user_reviews(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass
        
    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'user_reviews.html', {
        'reviews': reviews,
        'user_name': request.session.get('user_name')
    })

def delete_review(request, review_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        try:
            r = Review.objects.get(id=review_id)
            r.delete()
        except Review.DoesNotExist:
            pass
            
    return redirect('user_reviews')

def bus_bookings(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass
        
    bookings = Booking.objects.filter(booking_type='bus').order_by('-created_at')
    return render(request, 'booking_list.html', {
        'bookings': bookings,
        'booking_type': 'Bus',
        'icon': '🚌',
        'user_name': request.session.get('user_name')
    })

def train_bookings(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass
        
    bookings = Booking.objects.filter(booking_type='train').order_by('-created_at')
    return render(request, 'booking_list.html', {
        'bookings': bookings,
        'booking_type': 'Train',
        'icon': '🚂',
        'user_name': request.session.get('user_name')
    })

def flight_bookings(request):
    if 'user_id' not in request.session:
        return redirect('login')
        
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass
        
    bookings = Booking.objects.filter(booking_type='flight').order_by('-created_at')
    return render(request, 'booking_list.html', {
        'bookings': bookings,
        'booking_type': 'Flight',
        'icon': '✈️',
        'user_name': request.session.get('user_name')
    })

def delete_booking(request, booking_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        try:
            b = Booking.objects.get(id=booking_id)
            b_type = b.booking_type
            b.delete()
            return redirect(f'admin_{b_type}_bookings')
        except Booking.DoesNotExist:
            pass
            
    return redirect('dashboard')

def update_booking_status(request, booking_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        new_status = request.POST.get('status')
        try:
            b = Booking.objects.get(id=booking_id)
            if new_status in ['Confirmed', 'Completed', 'Cancelled']:
                b.status = new_status
                b.save()
            return redirect(f'admin_{b.booking_type}_bookings')
        except Booking.DoesNotExist:
            pass
            
    return redirect('dashboard')