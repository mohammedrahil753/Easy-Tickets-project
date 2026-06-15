from django.db import models

# Create your models here.
class user(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField()
    password=models.CharField(max_length=10)

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    category = models.CharField(max_length=50)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.subject} ({self.status})"


class Bus(models.Model):
    route       = models.CharField(max_length=200)          # "Delhi to Mumbai"
    bus_number  = models.CharField(max_length=50)
    operator    = models.CharField(max_length=100)
    departure   = models.CharField(max_length=100)          # "18 Jun 2026, 08:30"
    arrival     = models.CharField(max_length=100)
    duration    = models.CharField(max_length=50)           # "8 hrs 30 min"
    fare        = models.IntegerField(default=0)
    seats       = models.IntegerField(default=40)
    bus_type    = models.CharField(max_length=50, default='AC Sleeper')
    amenities   = models.TextField(blank=True, default='')
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bus {self.bus_number} | {self.route}"


class Train(models.Model):
    route        = models.CharField(max_length=200)
    train_number = models.CharField(max_length=50)
    train_name   = models.CharField(max_length=100)
    departure    = models.CharField(max_length=100)
    arrival      = models.CharField(max_length=100)
    duration     = models.CharField(max_length=50)
    fare         = models.IntegerField(default=0)
    seats        = models.IntegerField(default=100)
    class_type   = models.CharField(max_length=50, default='3A')
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Train {self.train_number} - {self.train_name} | {self.route}"


class Flight(models.Model):
    route          = models.CharField(max_length=200)
    flight_number  = models.CharField(max_length=50)
    airline        = models.CharField(max_length=100)
    departure      = models.CharField(max_length=100)
    arrival        = models.CharField(max_length=100)
    duration       = models.CharField(max_length=50)
    fare           = models.IntegerField(default=0)
    seats          = models.IntegerField(default=180)
    class_type     = models.CharField(max_length=50, default='Economy')
    check_in       = models.CharField(max_length=50, default='15 KG')
    cabin          = models.CharField(max_length=50, default='7 KG')
    created_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Flight {self.flight_number} ({self.airline}) | {self.route}"