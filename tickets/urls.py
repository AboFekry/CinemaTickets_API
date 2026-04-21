from django.urls import path 
from tickets import views
urlpatterns = [
 path('django/jsonrespose/',views.no_rest_no_model,name='json_response_view'),
   
]