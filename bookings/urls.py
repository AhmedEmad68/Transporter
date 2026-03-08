from django.urls import path
from .views import BookingCreateView, BookingListView

urlpatterns = [
    path("", BookingListView.as_view()),
    path("create/", BookingCreateView.as_view())
]
