from django.db import models

class Booking(models.Model):
    BOOKING_TYPES = [
        ('flight', 'Flight'),
        ('bus', 'Bus'),
        ('train', 'Train'),
    ]
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    booking_type = models.CharField(max_length=10, choices=BOOKING_TYPES)
    title = models.CharField(max_length=100) # e.g. "Delhi to Mumbai"
    pnr = models.CharField(max_length=50, unique=True) # e.g. "AI-NDB982"
    traveler = models.CharField(max_length=100, default='Mohammed Rahil')
    departure = models.CharField(max_length=100) # e.g. "18 June 2026, 08:30 hrs"
    fare = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')
    extra_info = models.TextField(blank=True, null=True) # e.g. "Vistara (UK-951) | Economy"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.booking_type.upper()} - {self.pnr} ({self.status})"


class Transaction(models.Model):
    PAYMENT_METHODS = [
        ('card', 'Credit/Debit Card'),
        ('netbanking', 'Net Banking'),
        ('upi', 'UPI'),
    ]
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Success', 'Success'),
        ('Failed', 'Failed'),
    ]

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='transactions')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    transaction_id = models.CharField(max_length=100, unique=True)
    amount = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"TXN - {self.transaction_id} ({self.payment_method}) - {self.status}"


class Review(models.Model):
    name = models.CharField(max_length=100)
    route = models.CharField(max_length=100, blank=True, null=True, default="General Query")
    rating = models.IntegerField(default=5)
    review_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.name} - Rating: {self.rating} stars"


class ContactRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    category = models.CharField(max_length=50)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    ticket_id = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket {self.ticket_id} ({self.category}) - {self.subject}"

class FrontendUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    password = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


