from django.contrib import admin
from .models import Category, Event, Booking, Feedback, UserInterest

admin.site.register(Category)
admin.site.register(Event)
admin.site.register(Booking)
admin.site.register(Feedback)
admin.site.register(UserInterest)