#translator between  views to model  && convert data (model) to json format

from rest_framework import serializers
from .models import Movie, Guest, Reservation

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'
        
        
class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'
        
        
class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model=Guest
        fields='__all__'
        
        
# uuid || slug