from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Event, EventRegistration


def event_list(request):
    events = Event.objects.filter(is_published=True, start_date__gte=timezone.now())
    return render(request, 'events/list.html', {'events': events})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    is_registered = False
    registration = None
    
    if request.user.is_authenticated:
        try:
            registration = EventRegistration.objects.get(event=event, member=request.user)
            is_registered = True
        except EventRegistration.DoesNotExist:
            pass
    
    return render(request, 'events/detail.html', {
        'event': event,
        'is_registered': is_registered,
        'registration': registration
    })


@login_required
def register_for_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    if event.is_members_only and not request.user.is_membership_active:
        messages.error(request, 'This event is for active members only.')
        return redirect('events:detail', pk=pk)
    
    if event.is_full:
        messages.error(request, 'This event is full.')
        return redirect('events:detail', pk=pk)
    
    registration, created = EventRegistration.objects.get_or_create(
        event=event,
        member=request.user,
        defaults={'status': 'confirmed'}
    )
    
    if created:
        messages.success(request, f'Successfully registered for {event.title}!')
    else:
        messages.info(request, 'You are already registered for this event.')
    
    return redirect('events:detail', pk=pk)


@login_required
def cancel_registration(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    try:
        registration = EventRegistration.objects.get(event=event, member=request.user)
        registration.delete()
        messages.success(request, 'Registration cancelled successfully.')
    except EventRegistration.DoesNotExist:
        messages.error(request, 'You are not registered for this event.')
    
    return redirect('events:detail', pk=pk)
