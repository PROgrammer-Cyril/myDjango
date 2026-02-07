from django.shortcuts import render
from .forms import AppointmentForm

def book_appointment(request):
    submitted = False
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            submitted = True
    else:
        form = AppointmentForm()
    
    return render(request, 'booking/book_appt.html', {'form': form, 'submitted': submitted})