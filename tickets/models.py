from django.db import models


# Guest ---Movie  ----- Reservation

class Movie(models.Model):
    name = models.CharField(max_length=10)
    duration = models.IntegerField()
    price = models.IntegerField()
    date =models.DateTimeField()



class Guest(models.Model):
    name=models.CharField(max_length=15)
    mobile = models.CharField(max_length=100)
    
    
    
    
class Reservation(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE ,related_name='reservations')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE,related_name='reservations')
    
    
    
    




