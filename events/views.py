
from django.db.models import Q, F, Count
from rest_framework import generics

from .models import Event
from .serializers import EventSerializer


# 1. List and Create Events
class EventListCreateView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.active_events()

        search = self.request.query_params.get('search')
        category = self.request.query_params.get('category')
        max_price = self.request.query_params.get('max_price')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        if category:
            queryset = queryset.filter(category__slug=category)

        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset.annotate(
            attendee_count=Count('attendees')
        )


# 2. Retrieve, Update and Delete Event
class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


# 3. Filter Events (Price < 50 OR Web Development)
class DiscountedEventView(generics.ListAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        return Event.objects.filter(
            Q(price__lt=50) | Q(category__slug='web-dev')
        ).select_related(
            'category',
            'organizer'
        ).annotate(
            attendee_count=Count('attendees')
        )


# 4. Find Events Exceeding Capacity
class OverCapacityEventView(generics.ListAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        return Event.objects.annotate(
            attendee_count=Count('attendees')
        ).filter(
            attendee_count__gt=F('max_capacity')
        )
