from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Itinerary

def itinerary_list(request):
    itineraries = Itinerary.objects.all()
    return render(request, 'itineraries/list.html', {'itineraries': itineraries})

@login_required
def itinerary_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration = request.POST.get('duration_days')
        Itinerary.objects.create(
            user=request.user,
            title=title,
            description=description,
            duration_days=duration
        )
        return redirect('itinerary_list')
    return render(request, 'itineraries/itinerary_form.html')
