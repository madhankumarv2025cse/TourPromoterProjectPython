from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Guide, Booking

def guide_list(request):
    guides = Guide.objects.all()
    return render(request, 'guides/list.html', {'guides': guides})

@login_required
def book_guide(request, pk):
    guide = get_object_or_404(Guide, pk=pk)
    if request.method == 'POST':
        # Simple booking for now
        date = request.POST.get('booking_date')
        Booking.objects.create(
            guide=guide,
            tourist=request.user,
            tourist_name=request.user.get_full_name() or request.user.username,
            tourist_email=request.user.email,
            booking_date=date
        )
        return redirect('guide_list')
    return render(request, 'guides/booking_form.html', {'guide': guide})
