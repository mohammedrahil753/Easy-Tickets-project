from django.shortcuts import render, redirect
import random
import string
from django.core.management import call_command
from backend.models import ContactMessage
from .models import FrontendUser, Review, Booking

def seed_database_bookings():
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass

    if Booking.objects.count() == 0:
        Booking.objects.create(
            id=101,
            booking_type='bus',
            title='Mumbai to Pune',
            pnr='ET-B-73629',
            traveler='Mohammed Rahil',
            departure='15 June 2026, 21:00 hrs',
            fare=650,
            status='Confirmed',
            extra_info='Orange Tours & Travels | Seat L5',
        )
        Booking.objects.create(
            id=102,
            booking_type='flight',
            title='Delhi to Mumbai',
            pnr='AI-NDB982',
            traveler='Mohammed Rahil',
            departure='18 June 2026, 08:30 hrs',
            fare=4899,
            status='Confirmed',
            extra_info='Vistara (UK-951) | Economy',
        )
        Booking.objects.create(
            id=103,
            booking_type='train',
            title='Bangalore to Chennai',
            pnr='432-8729381',
            traveler='Mohammed Rahil',
            departure='05 May 2026',
            fare=1450,
            status='Completed',
            extra_info='Shatabdi Express (12027) | B3 - Coach Seat 24',
        )
        Booking.objects.create(
            id=104,
            booking_type='bus',
            title='Pune to Mumbai',
            pnr='ET-B-23450',
            traveler='Mohammed Rahil',
            departure='25 April 2026',
            fare=450,
            status='Cancelled',
            extra_info='SRS Travels | Fully Refunded',
        )

# Create your views here.
def home(request):
    return render(request, 'home.html')

def bus(request):
    return render(request, 'bus.html')

def train(request):
    return render(request, 'train.html')

def flight(request):
    return render(request, 'flight.html')

def searchbus(request):
    return render(request, 'searchbus.html')

def searchtrain(request):
    return render(request, 'searchtrain.html')

def searchflight(request):
    return render(request, 'searchflight.html')

def signin(request):
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass

    if request.method == "POST":
        action = request.POST.get('action')
        if action == 'register':
            name = request.POST.get('name')
            email = request.POST.get('email')
            mobile = request.POST.get('mobile')
            password = request.POST.get('password')
            
            if FrontendUser.objects.filter(email=email).exists():
                return render(request, 'signin.html', {
                    'register_error': 'Email address already registered.',
                    'active_tab': 'register'
                })
            
            FrontendUser.objects.create(
                name=name,
                email=email,
                mobile=mobile,
                password=password
            )
            return render(request, 'signin.html', {
                'msg': 'Account successfully created! Please log in.',
                'active_tab': 'login'
            })
            
        elif action == 'login':
            email_or_mobile = request.POST.get('email')
            password = request.POST.get('password')
            
            try:
                if '@' in email_or_mobile:
                    u = FrontendUser.objects.get(email=email_or_mobile, password=password)
                else:
                    u = FrontendUser.objects.get(mobile=email_or_mobile, password=password)
                    
                request.session['frontend_user_id'] = u.id
                request.session['frontend_user_name'] = u.name
                request.session['frontend_user_email'] = u.email
                request.session.modified = True
                return redirect('home')
            except FrontendUser.DoesNotExist:
                return render(request, 'signin.html', {
                    'login_error': 'Invalid email/mobile or password.',
                    'active_tab': 'login'
                })
                
    return render(request, 'signin.html', {'active_tab': 'login'})

def bookings(request):
    seed_database_bookings()
    
    # Handle payment success redirection
    success_param = request.GET.get('success')
    if success_param == '1' and 'pending_payment' in request.session:
        pending = request.session['pending_payment']
        pnr_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        pnr = f"ET-{pending['type'][0].upper()}-{pnr_code}"
        
        # Avoid duplicate additions
        if not Booking.objects.filter(pnr=pnr).exists():
            Booking.objects.create(
                booking_type=pending['type'],
                title='Delhi to Mumbai' if pending['type'] == 'flight' else ('Mumbai to Pune' if pending['type'] == 'bus' else 'Delhi to Chennai'),
                pnr=pnr,
                traveler='Mohammed Rahil',
                departure='22 June 2026, 10:00 hrs',
                fare=int(pending['fare']),
                status='Confirmed',
                extra_info=pending['item'],
            )
        
        # Clear pending payment
        if 'pending_payment' in request.session:
            del request.session['pending_payment']
            request.session.modified = True

    # Handle cancellation redirection
    cancelled_id = request.GET.get('cancelled')
    if cancelled_id:
        try:
            Booking.objects.filter(id=cancelled_id).update(status='Cancelled')
        except Exception as e:
            pass

    bookings_list = Booking.objects.all().order_by('-created_at')
    return render(request, 'bookings.html', {'bookings': bookings_list})

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        category = request.POST.get('category')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name,
            email=email,
            category=category,
            subject=subject,
            message=message
        )
        return render(request, 'contact.html', {'msg': 'Your message has been sent successfully. Support will contact you shortly!'})
    return render(request, 'contact.html')

def reviews(request):
    try:
        call_command('makemigrations', 'frontend', interactive=False)
        call_command('migrate', 'frontend', interactive=False)
    except Exception as e:
        pass

    if request.method == "POST":
        action = request.POST.get('action', 'create')
        
        if action == 'create':
            name = request.POST.get('name')
            route = request.POST.get('route') or "General Query"
            rating = int(request.POST.get('rating', 5))
            review_text = request.POST.get('review_text')
            
            if name and review_text:
                r_obj = Review.objects.create(
                    name=name,
                    route=route,
                    rating=rating,
                    review_text=review_text
                )
                my_ids = request.session.get('my_review_ids', [])
                my_ids.append(r_obj.id)
                request.session['my_review_ids'] = my_ids
                request.session.modified = True
                return redirect(f'/reviews/?created_id={r_obj.id}')
                
        elif action == 'update':
            review_id = request.POST.get('review_id')
            try:
                r = Review.objects.get(id=review_id)
                session_name = request.session.get('frontend_user_name')
                post_name = request.POST.get('name')
                is_owner = (session_name and session_name.lower() == r.name.lower()) or \
                           (post_name and post_name.lower() == r.name.lower()) or \
                           (int(review_id) in request.session.get('my_review_ids', []))
                if is_owner:
                    r.route = request.POST.get('route') or "General Query"
                    r.rating = int(request.POST.get('rating', 5))
                    r.review_text = request.POST.get('review_text')
                    r.save()
            except Review.DoesNotExist:
                pass
            return redirect('reviews')
                
        elif action == 'delete':
            review_id = request.POST.get('review_id')
            try:
                r = Review.objects.get(id=review_id)
                session_name = request.session.get('frontend_user_name')
                post_name = request.POST.get('name')
                is_owner = (session_name and session_name.lower() == r.name.lower()) or \
                           (post_name and post_name.lower() == r.name.lower()) or \
                           (int(review_id) in request.session.get('my_review_ids', []))
                if is_owner:
                    r.delete()
                    my_ids = request.session.get('my_review_ids', [])
                    if r.id in my_ids:
                        my_ids.remove(r.id)
                        request.session['my_review_ids'] = my_ids
                        request.session.modified = True
            except Review.DoesNotExist:
                pass
            return redirect(f'/reviews/?deleted_id={review_id}')
                
        return redirect('reviews')

    reviews = Review.objects.all().order_by('-created_at')
    return render(request, 'reviews.html', {'reviews': reviews})

def proceedtobookbus(request):
    return render(request, 'proceedtobookbus.html')

def proceedtobooktrain(request):
    return render(request, 'proceedtobooktrain.html')

def bookflight(request):
    return render(request, 'bookflight.html')

def forgottenpassword(request):
    return render(request, 'forgottenpassword.html')

def termsandcondition(request):
    return render(request, 'termsandcondition.html')

def aboutus(request):
    return render(request, 'aboutus.html')

def privecypolicy(request):
    return render(request, 'privecypolicy.html')

def cancelbooking(request):
    return render(request, 'cancelbooking.html')

def card(request):
    fare = request.GET.get('fare')
    item = request.GET.get('item')
    booking_type = request.GET.get('type')
    if fare and item and booking_type:
        request.session['pending_payment'] = {
            'fare': fare,
            'item': item,
            'type': booking_type,
        }
        request.session.modified = True
    return render(request, 'card.html')

def netbanking(request):
    fare = request.GET.get('fare')
    item = request.GET.get('item')
    booking_type = request.GET.get('type')
    if fare and item and booking_type:
        request.session['pending_payment'] = {
            'fare': fare,
            'item': item,
            'type': booking_type,
        }
        request.session.modified = True
    return render(request, 'netbanking.html')

def upi(request):
    fare = request.GET.get('fare')
    item = request.GET.get('item')
    booking_type = request.GET.get('type')
    if fare and item and booking_type:
        request.session['pending_payment'] = {
            'fare': fare,
            'item': item,
            'type': booking_type,
        }
        request.session.modified = True
    return render(request, 'upi.html')

def frontend_logout(request):
    if 'frontend_user_id' in request.session:
        del request.session['frontend_user_id']
    if 'frontend_user_name' in request.session:
        del request.session['frontend_user_name']
    if 'frontend_user_email' in request.session:
        del request.session['frontend_user_email']
    request.session.modified = True
    return redirect('home')