
from django.db import models
from django.conf import settings
from django.db.models import Q, F, Count


# Custom Manager for Event
class EventManager(models.Manager):

    def active_events(self):
        return self.get_queryset().filter(
            is_active=True
        ).select_related(
            'category',
            'organizer'
        )


# Category Model
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


# Event Model
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='events'
    )

    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    date = models.DateTimeField()
    location = models.CharField(max_length=200)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    max_capacity = models.PositiveIntegerField()

    is_active = models.BooleanField(default=True)

    attendees = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='registered_events',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    objects = EventManager()

    def __str__(self):
        return self.title


# Q Objects
def get_discounted_or_web_events():
    return Event.objects.filter(
        Q(price__lt=50) | Q(category__slug='web-dev')
    )


# F Expressions
def get_over_capacity_events():
    return Event.objects.annotate(
        attendee_count=Count('attendees')
    ).filter(
        attendee_count__gt=F('max_capacity')
    )
