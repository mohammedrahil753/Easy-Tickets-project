from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.management import call_command
from .models import user, ContactMessage, Bus, Train, Flight
from frontend.models import FrontendUser, Review, Booking
from frontend.views import seed_database_reviews, seed_database_bookings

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
        
    try:
        call_command('makemigrations', 'backend', interactive=False)
        call_command('migrate', 'backend', interactive=False)
    except Exception as e:
        pass
        
    # Clean up existing duplicate ContactMessages (retaining the oldest one)
    seen = set()
    for msg in list(ContactMessage.objects.all().order_by('created_at')):
        identifier = (msg.name, msg.email, msg.category, msg.subject, msg.message)
        if identifier in seen:
            msg.delete()
        else:
            seen.add(identifier)
            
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
        
    seed_database_reviews()
        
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
        
    seed_database_bookings()
        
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
        
    seed_database_bookings()
        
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
        
    seed_database_bookings()
        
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
            if new_status in ['Pending', 'Confirmed', 'Completed', 'Cancelled']:
                b.status = new_status
                b.save()
            return redirect(f'admin_{b.booking_type}_bookings')
        except Booking.DoesNotExist:
            pass
            
    return redirect('dashboard')

def update_contact_message_status(request, message_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        new_status = request.POST.get('status')
        try:
            msg = ContactMessage.objects.get(id=message_id)
            if new_status in ['Pending', 'In Progress', 'Resolved']:
                msg.status = new_status
                msg.save()
        except ContactMessage.DoesNotExist:
            pass
            
    return redirect('contact_messages')

def delete_contact_message(request, message_id):
    if 'user_id' not in request.session:
        return redirect('login')
        
    if request.method == "POST":
        try:
            msg = ContactMessage.objects.get(id=message_id)
            msg.delete()
        except ContactMessage.DoesNotExist:
            pass
            
    return redirect('contact_messages')


# ─────────────────────────────────────────────
# BUS MANAGEMENT
# ─────────────────────────────────────────────

def _run_backend_migrations():
    try:
        call_command('makemigrations', 'backend', interactive=False)
        call_command('migrate', 'backend', interactive=False)
    except Exception:
        pass


def seed_database_transport():
    _run_backend_migrations()
    
    if Bus.objects.count() == 0:
        Bus.objects.create(
            route='Mumbai to Pune',
            bus_number='MH-12-AB-1234',
            operator='Orange Tours & Travels',
            bus_type='AC Sleeper',
            seats=40,
            fare=650,
            amenities='WiFi, Charging Port, Blanket, Water Bottle',
            departure='15 June 2026, 09:00 PM',
            arrival='16 June 2026, 01:30 AM',
            duration='4 hrs 30 min'
        )
        Bus.objects.create(
            route='Pune to Mumbai',
            bus_number='MH-14-XY-5678',
            operator='SRS Travels',
            bus_type='AC Seater',
            seats=40,
            fare=450,
            amenities='Charging Port, Water Bottle',
            departure='25 April 2026, 02:30 PM',
            arrival='25 April 2026, 07:00 PM',
            duration='4 hrs 30 min'
        )
        
    if Train.objects.count() == 0:
        Train.objects.create(
            route='Bangalore to Chennai',
            train_number='12027',
            train_name='Shatabdi Express',
            class_type='3A',
            seats=100,
            fare=1450,
            departure='05 May 2026, 06:20 AM',
            arrival='05 May 2026, 11:30 AM',
            duration='5 hrs 10 min'
        )
        Train.objects.create(
            route='Chennai to Bangalore',
            train_number='12028',
            train_name='Shatabdi Express',
            class_type='CC',
            seats=120,
            fare=950,
            departure='06 May 2026, 03:30 PM',
            arrival='06 May 2026, 08:45 PM',
            duration='5 hrs 15 min'
        )
        
    if Flight.objects.count() == 0:
        Flight.objects.create(
            route='Bangalore (BLR) To Delhi (DEL)',
            flight_number='6E-2100',
            airline='IndiGo',
            class_type='Economy',
            seats=180,
            fare=2500,
            departure='07:00 AM',
            arrival='09:11 AM',
            duration='2h 10m',
            check_in='15 KG',
            cabin='7 KG'
        )
        Flight.objects.create(
            route='Delhi to Mumbai',
            flight_number='UK-951',
            airline='Vistara',
            class_type='Economy',
            seats=180,
            fare=4899,
            departure='18 June 2026, 08:30 AM',
            arrival='18 June 2026, 10:45 AM',
            duration='2 hrs 15 min',
            check_in='20 KG',
            cabin='7 KG'
        )


def admin_buses(request):
    if 'user_id' not in request.session:
        return redirect('login')
    seed_database_transport()
    buses = Bus.objects.all().order_by('-created_at')
    return render(request, 'transport_list.html', {
        'items': buses,
        'transport_type': 'bus',
        'type_display': 'Bus',
        'type_display_plural': 'Buses',
        'icon': '🚌',
        'add_url': 'admin_add_bus',
        'edit_url': 'admin_edit_bus',
        'delete_url': 'admin_delete_bus',
        'user_name': request.session.get('user_name'),
    })


def admin_add_bus(request):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    error = None
    success = None
    if request.method == 'POST':
        route      = request.POST.get('route', '').strip()
        bus_number = request.POST.get('bus_number', '').strip()
        operator   = request.POST.get('operator', '').strip()
        departure  = request.POST.get('departure', '').strip()
        arrival    = request.POST.get('arrival', '').strip()
        duration   = request.POST.get('duration', '').strip()
        fare       = request.POST.get('fare', '0').strip()
        seats      = request.POST.get('seats', '40').strip()
        bus_type   = request.POST.get('bus_type', 'AC Sleeper').strip()
        amenities  = request.POST.get('amenities', '').strip()
        if not all([route, bus_number, operator, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                Bus.objects.create(
                    route=route, bus_number=bus_number, operator=operator,
                    departure=departure, arrival=arrival, duration=duration,
                    fare=int(fare or 0), seats=int(seats or 40),
                    bus_type=bus_type, amenities=amenities
                )
                success = f'Bus "{route}" added successfully!'
            except Exception as e:
                error = str(e)
    return render(request, 'transport_add.html', {
        'transport_type': 'bus', 'type_display': 'Bus', 'icon': '🚌',
        'list_url': 'admin_buses', 'error': error, 'success': success,
        'user_name': request.session.get('user_name'),
    })


def admin_delete_bus(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        Bus.objects.filter(pk=pk).delete()
    return redirect('admin_buses')


# ─────────────────────────────────────────────
# TRAIN MANAGEMENT
# ─────────────────────────────────────────────

def admin_trains(request):
    if 'user_id' not in request.session:
        return redirect('login')
    seed_database_transport()
    trains = Train.objects.all().order_by('-created_at')
    return render(request, 'transport_list.html', {
        'items': trains,
        'transport_type': 'train',
        'type_display': 'Train',
        'type_display_plural': 'Trains',
        'icon': '🚂',
        'add_url': 'admin_add_train',
        'edit_url': 'admin_edit_train',
        'delete_url': 'admin_delete_train',
        'user_name': request.session.get('user_name'),
    })


def admin_add_train(request):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    error = None
    success = None
    if request.method == 'POST':
        route        = request.POST.get('route', '').strip()
        train_number = request.POST.get('train_number', '').strip()
        train_name   = request.POST.get('train_name', '').strip()
        departure    = request.POST.get('departure', '').strip()
        arrival      = request.POST.get('arrival', '').strip()
        duration     = request.POST.get('duration', '').strip()
        fare         = request.POST.get('fare', '0').strip()
        seats        = request.POST.get('seats', '100').strip()
        class_type   = request.POST.get('class_type', '3A').strip()
        if not all([route, train_number, train_name, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                Train.objects.create(
                    route=route, train_number=train_number, train_name=train_name,
                    departure=departure, arrival=arrival, duration=duration,
                    fare=int(fare or 0), seats=int(seats or 100), class_type=class_type
                )
                success = f'Train "{train_name}" added successfully!'
            except Exception as e:
                error = str(e)
    return render(request, 'transport_add.html', {
        'transport_type': 'train', 'type_display': 'Train', 'icon': '🚂',
        'list_url': 'admin_trains', 'error': error, 'success': success,
        'user_name': request.session.get('user_name'),
    })


def admin_delete_train(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        Train.objects.filter(pk=pk).delete()
    return redirect('admin_trains')


# ─────────────────────────────────────────────
# FLIGHT MANAGEMENT
# ─────────────────────────────────────────────

def admin_flights(request):
    if 'user_id' not in request.session:
        return redirect('login')
    seed_database_transport()
    flights = Flight.objects.all().order_by('-created_at')
    return render(request, 'transport_list.html', {
        'items': flights,
        'transport_type': 'flight',
        'type_display': 'Flight',
        'type_display_plural': 'Flights',
        'icon': '✈️',
        'add_url': 'admin_add_flight',
        'edit_url': 'admin_edit_flight',
        'delete_url': 'admin_delete_flight',
        'user_name': request.session.get('user_name'),
    })


def admin_add_flight(request):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    error = None
    success = None
    if request.method == 'POST':
        route         = request.POST.get('route', '').strip()
        flight_number = request.POST.get('flight_number', '').strip()
        airline       = request.POST.get('airline', '').strip()
        departure     = request.POST.get('departure', '').strip()
        arrival       = request.POST.get('arrival', '').strip()
        duration      = request.POST.get('duration', '').strip()
        fare          = request.POST.get('fare', '0').strip()
        seats         = request.POST.get('seats', '180').strip()
        class_type    = request.POST.get('class_type', 'Economy').strip()
        check_in      = request.POST.get('check_in', '15 KG').strip()
        cabin         = request.POST.get('cabin', '7 KG').strip()
        if not all([route, flight_number, airline, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                Flight.objects.create(
                    route=route, flight_number=flight_number, airline=airline,
                    departure=departure, arrival=arrival, duration=duration,
                    fare=int(fare or 0), seats=int(seats or 180), class_type=class_type,
                    check_in=check_in, cabin=cabin
                )
                success = f'Flight "{flight_number}" ({airline}) added successfully!'
            except Exception as e:
                error = str(e)
    return render(request, 'transport_add.html', {
        'transport_type': 'flight', 'type_display': 'Flight', 'icon': '✈️',
        'list_url': 'admin_flights', 'error': error, 'success': success,
        'user_name': request.session.get('user_name'),
    })


def admin_delete_flight(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    if request.method == 'POST':
        Flight.objects.filter(pk=pk).delete()
    return redirect('admin_flights')


def admin_edit_bus(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    try:
        item = Bus.objects.get(pk=pk)
    except Bus.DoesNotExist:
        return redirect('admin_buses')
    error = None
    success = None
    if request.method == 'POST':
        route      = request.POST.get('route', '').strip()
        bus_number = request.POST.get('bus_number', '').strip()
        operator   = request.POST.get('operator', '').strip()
        departure  = request.POST.get('departure', '').strip()
        arrival    = request.POST.get('arrival', '').strip()
        duration   = request.POST.get('duration', '').strip()
        fare       = request.POST.get('fare', '0').strip()
        seats      = request.POST.get('seats', '40').strip()
        bus_type   = request.POST.get('bus_type', 'AC Sleeper').strip()
        amenities  = request.POST.get('amenities', '').strip()
        if not all([route, bus_number, operator, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                item.route = route
                item.bus_number = bus_number
                item.operator = operator
                item.departure = departure
                item.arrival = arrival
                item.duration = duration
                item.fare = int(fare or 0)
                item.seats = int(seats or 40)
                item.bus_type = bus_type
                item.amenities = amenities
                item.save()
                return redirect('admin_buses')
            except Exception as e:
                error = str(e)
    return render(request, 'transport_edit.html', {
        'item': item,
        'transport_type': 'bus',
        'type_display': 'Bus',
        'icon': '🚌',
        'list_url': 'admin_buses',
        'error': error,
        'success': success,
        'user_name': request.session.get('user_name'),
    })


def admin_edit_train(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    try:
        item = Train.objects.get(pk=pk)
    except Train.DoesNotExist:
        return redirect('admin_trains')
    error = None
    success = None
    if request.method == 'POST':
        route        = request.POST.get('route', '').strip()
        train_number = request.POST.get('train_number', '').strip()
        train_name   = request.POST.get('train_name', '').strip()
        departure    = request.POST.get('departure', '').strip()
        arrival      = request.POST.get('arrival', '').strip()
        duration     = request.POST.get('duration', '').strip()
        fare         = request.POST.get('fare', '0').strip()
        seats        = request.POST.get('seats', '100').strip()
        class_type   = request.POST.get('class_type', '3A').strip()
        if not all([route, train_number, train_name, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                item.route = route
                item.train_number = train_number
                item.train_name = train_name
                item.departure = departure
                item.arrival = arrival
                item.duration = duration
                item.fare = int(fare or 0)
                item.seats = int(seats or 100)
                item.class_type = class_type
                item.save()
                return redirect('admin_trains')
            except Exception as e:
                error = str(e)
    return render(request, 'transport_edit.html', {
        'item': item,
        'transport_type': 'train',
        'type_display': 'Train',
        'icon': '🚂',
        'list_url': 'admin_trains',
        'error': error,
        'success': success,
        'user_name': request.session.get('user_name'),
    })


def admin_edit_flight(request, pk):
    if 'user_id' not in request.session:
        return redirect('login')
    _run_backend_migrations()
    try:
        item = Flight.objects.get(pk=pk)
    except Flight.DoesNotExist:
        return redirect('admin_flights')
    error = None
    success = None
    if request.method == 'POST':
        route         = request.POST.get('route', '').strip()
        flight_number = request.POST.get('flight_number', '').strip()
        airline       = request.POST.get('airline', '').strip()
        departure     = request.POST.get('departure', '').strip()
        arrival       = request.POST.get('arrival', '').strip()
        duration      = request.POST.get('duration', '').strip()
        fare          = request.POST.get('fare', '0').strip()
        seats         = request.POST.get('seats', '180').strip()
        class_type    = request.POST.get('class_type', 'Economy').strip()
        check_in      = request.POST.get('check_in', '15 KG').strip()
        cabin         = request.POST.get('cabin', '7 KG').strip()
        if not all([route, flight_number, airline, departure, arrival, duration]):
            error = 'All required fields must be filled.'
        else:
            try:
                item.route = route
                item.flight_number = flight_number
                item.airline = airline
                item.departure = departure
                item.arrival = arrival
                item.duration = duration
                item.fare = int(fare or 0)
                item.seats = int(seats or 180)
                item.class_type = class_type
                item.check_in = check_in
                item.cabin = cabin
                item.save()
                return redirect('admin_flights')
            except Exception as e:
                error = str(e)
    return render(request, 'transport_edit.html', {
        'item': item,
        'transport_type': 'flight',
        'type_display': 'Flight',
        'icon': '✈️',
        'list_url': 'admin_flights',
        'error': error,
        'success': success,
        'user_name': request.session.get('user_name'),
    })