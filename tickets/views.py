from django.shortcuts import render
from django.http import JsonResponse 
from .models import *
from rest_framework.decorators import api_view
from .serializers import *
from rest_framework.response import Response
from rest_framework import status,filters
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound
from rest_framework import generics,mixins
# 1  without Rest and no model queary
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

# 2 model data default django without rest framework
def no_rest_from_model(request):
    data=Guest.objects.all()
    response={
      'guests':list(data.values('name','mobile')),
    }
    return JsonResponse(response,safe=False)


  
# 3 rest framework with model data
# Function based view


#3.1 GET POST 
@api_view(['GET','POST']) # work before the view function
def FBV_List(request):
  if request.method=='GET':
    data=Guest.objects.all()
    serializer=GuestSerializer(data,many=True) # convert data to json format
    return Response(serializer.data)
  
  elif request.method=='POST':
    # here we will create new guest
    serializer=GuestSerializer(data=request.data) # convert data to json format
    if serializer.is_valid():
      serializer.save() # save data to database
      return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)

#3.2 GET PUT DELETE
@api_view(['GET','PUT','DELETE'])
def FBV_pk(request,pk):
  try:
    guest=Guest.objects.get(pk=pk)
  except Guest.DoesNotExist:
    return Response(status=status.HTTP_404_NOT_FOUND)
  
  if request.method=='GET':
    serializer=GuestSerializer(guest) # convert data to json format
    return Response(serializer.data)
  
  elif request.method=='PUT':
    serializer=GuestSerializer(guest,data=request.data) # convert data to json format
    if serializer.is_valid():
      serializer.save() # save data to database
      return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
  
  elif request.method=='DELETE':
    guest.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
  
  
  
# CBV class based view 
#4.1 ListCreateAPIView
#4.2 RetrieveUpdateDestroyAPIView
class CBV_list(APIView):
  def get(self,request):
    data=Guest.objects.all()
    serializer=GuestSerializer(data,many=True) # convert data to json format
    return Response(serializer.data)
  
  def post(self,request):
    serializer=GuestSerializer(data=request.data) # convert data to json format
    if serializer.is_valid():
      serializer.save() # save data to database
      return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
  
class CBV_pk(APIView):

    def get_object(self, pk):
        try:
            return Guest.objects.get(pk=pk)
        except Guest.DoesNotExist:
            raise NotFound("Guest not found")

    def get(self, request, pk):
        guest = self.get_object(pk)
        serializer = GuestSerializer(guest)
        return Response(serializer.data)

    def put(self, request, pk):
        guest = self.get_object(pk)
        serializer = GuestSerializer(guest, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        guest = self.get_object(pk)
        guest.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
      
      
      
#5 mixins  && generics based class
class mixins_list(mixins.ListModelMixin,
                  mixins.CreateModelMixin,
                  generics.GenericAPIView):
  queryset=Guest.objects.all()
  serializer_class=GuestSerializer
  
  def get(self,request):
    return self.list(request)
  
  def post(self,request):
    return self.create(request)