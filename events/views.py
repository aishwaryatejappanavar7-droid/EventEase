from django.utils import timezone
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .models import Event, Booking, Feedback, Category, UserInterest


def home(request):
    events = Event.objects.all().order_by('date')
    categories = Category.objects.all()

    search_query = request.GET.get('search', '')
    selected_category = request.GET.get('category', '')

    if search_query:
        events = events.filter(title__icontains=search_query)

    if selected_category:
        events = events.filter(category__name=selected_category)

    recommended_events = Event.objects.none()

    if request.user.is_authenticated:
        user_interests = UserInterest.objects.filter(
            user=request.user
        ).values_list('category_id', flat=True)

        recommended_events = Event.objects.filter(
            category_id__in=user_interests,
            date__gte=timezone.now()
        ).order_by('date')

        recommended_events = recommended_events.exclude(
    id__in=Booking.objects.filter(
        user=request.user
    ).values_list('event_id', flat=True)
)

    return render(request, 'events/home.html', {
        'events': events,
        'categories': categories,
        'search_query': search_query,
        'selected_category': selected_category,
        'recommended_events': recommended_events,
    })

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'events/event_detail.html', {'event': event})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'events/register.html', {'form': form})


@login_required
def book_event(request, event_id):
    if request.method == 'POST':
        event = get_object_or_404(Event, id=event_id)

        if Booking.objects.filter(user=request.user, event=event).exists():
            messages.info(request, 'You have already booked this event.')
        elif Booking.objects.filter(event=event).count() >= event.capacity:
            messages.error(request, 'Sorry, this event is fully booked.')
        else:
            Booking.objects.create(user=request.user, event=event)
            messages.success(request, 'Your booking is confirmed!')

        return redirect('event_detail', event_id=event.id)

    return redirect('event_detail', event_id=event_id)


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(
        user=request.user
    ).select_related('event', 'event__category').order_by('-booking_date')

    return render(request, 'events/my_bookings.html', {
        'bookings': bookings
    })

@login_required
def cancel_booking(request, booking_id):
    if request.method == 'POST':
        booking = get_object_or_404(
            Booking,
            id=booking_id,
            user=request.user
        )
        booking.delete()
        messages.success(request, 'Your booking has been cancelled.')

    return redirect('my_bookings')


@login_required
def submit_feedback(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        if rating and comment:
            Feedback.objects.create(
                user=request.user,
                event=event,
                rating=rating,
                comment=comment
            )
            messages.success(request, 'Thank you for your feedback!')

    return redirect('event_detail', event_id=event.id)


@staff_member_required
def organizer_dashboard(request):
    events = Event.objects.all().order_by('date')
    bookings = Booking.objects.select_related(
        'user', 'event'
    ).order_by('-booking_date')

    total_events = Event.objects.count()
    total_bookings = Booking.objects.count()
    total_feedback = Feedback.objects.count()

    return render(request, 'events/organizer_dashboard.html', {
        'events': events,
        'bookings': bookings,
        'total_events': total_events,
        'total_bookings': total_bookings,
        'total_feedback': total_feedback,
    })
@login_required
def manage_interests(request):
    categories = Category.objects.all()
    user_interests = UserInterest.objects.filter(user=request.user)

    if request.method == 'POST':
        selected_categories = request.POST.getlist('categories')

        UserInterest.objects.filter(user=request.user).delete()

        for category_id in selected_categories:
            UserInterest.objects.create(
                user=request.user,
                category_id=category_id
            )

        messages.success(request, 'Your interests have been updated!')
        return redirect('home')

    selected_ids = user_interests.values_list(
        'category_id', flat=True
    )

    return render(request, 'events/manage_interests.html', {
        'categories': categories,
        'selected_ids': selected_ids,
    })