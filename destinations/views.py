from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from .models import Destination

def index(request):
    destinations = Destination.objects.all()[:6]
    return render(request, 'home.html', {'destinations': destinations})

def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations/list.html', {'destinations': destinations})

def destination_detail(request, pk):
    destination = Destination.objects.get(pk=pk)
    return render(request, 'destinations/detail.html', {'destination': destination})

class DestinationCreateView(CreateView):
    model = Destination
    fields = ['name', 'location', 'description', 'best_time_to_visit', 'image_url']
    template_name = 'destinations/destination_form.html'
    success_url = reverse_lazy('destination_list')
