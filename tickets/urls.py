from django.urls import path 
from tickets import views
urlpatterns = [
  #1
 path('django/jsonrespose/',views.no_rest_no_model,name='json_response_view'),
 
 #2
 path('django/jsonresposefrommodel/',views.no_rest_from_model,name='json_response_from_model'),
   
   
  #3
  path('rest/fbv/',views.FBV_List,name='rest_fbv_list'),
  path('rest/fbv/<int:pk>/',views.FBV_pk,name='rest_fbv_pk'),
  
  
  #4 in class based view we have to use as_view() method to call the view
  path('rest/cbv/',views.CBV_list.as_view(),name='rest_cbv_list'),
  #path('rest/cbv/<int:pk>/',views.CBV_pk.as_view(),name='rest_cbv_pk'),
]