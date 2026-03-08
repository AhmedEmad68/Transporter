# from django.shortcuts import render
from rest_framework import generics
from .models import Booking
from .serializers import BookingSerializer

# Create your views here.

class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

class BookingListView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer