from django.shortcuts import render
from django.http import JsonResponse

from .models import *
# without Rest and no model queary
def no_rest_no_model(request):
  guests=[
    {
      'id':1,
      'name':'Ahmed',
      'mobile':'01000000000'
    },
    {
      'id':2,
      'name':'mans',
      'mobile':'0154000000'
    }
  ]

  return JsonResponse(guests,safe=False)


def no_rest_from_model(request):
  data=Guest.objects.all()
  response={
    'guests':list(data.values('name','mobile'))
  }
  return JsonResponse(response)


  
