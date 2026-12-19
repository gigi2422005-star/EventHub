
from django.urls import path
from .views import (
    EventListCreateView,
    EventDetailView,
    DiscountedEventView,
    OverCapacityEventView,
)

urlpatterns = [
    path('', EventListCreateView.as_view(), name='event-list-create'),
    path('<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('discounted/', DiscountedEventView.as_view(), name='discounted-events'),
    path('over-capacity/', OverCapacityEventView.as_view(), name='over-capacity-events'),
]
