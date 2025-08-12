from django.shortcuts import render
from .models import Destination
from django.core.mail import send_mail
from django.core.paginator import Paginator
from .forms import DestinationForm,ContactForm
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.conf import settings


def index(request):
    return render(request, 'index.html')

@never_cache
def destination(request):
    destinations = Destination.objects.all()
    search_querie = None
    if request.method == 'GET':
        search_querie = request.GET.get('search')
        if search_querie is not None:
            destinations = destinations.filter(name__icontains=search_querie)
    
    pagination = Paginator(destinations, 6) 
    page_number = request.GET.get('page')
    destination = pagination.get_page(page_number)
    
    
    data ={
        'destination': destination,
        'search_querie': search_querie,
    }
    return render(request, 'destination.html', data)

@never_cache
def detail(request,slug):
    destinations = Destination.objects.get(slug_feild = slug)
    data={
        'destinations': destinations,
    }
    return render(request, 'details.html',data)

@never_cache
@login_required
def country_form(request):
    form = DestinationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return render(request, 'country_form.html', {'form': form, 'success': True})
    return render(request, 'country_form.html', {'form': form}) 


@never_cache
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = request.POST.get('name')
            email = request.POST.get('email')
            subject = request.POST.get('subject')
            message = request.POST.get('message')

            full_message = f"Message from {name} ({email}):\n\n{message}"

            send_mail(
                subject=subject,
                message=full_message,
                from_email=settings.EMAIL_HOST_USER,  # your verified sender
                recipient_list=[settings.COMPANY_EMAIL],  # or whoever should receive it
                fail_silently=False,
            )

            return render(request, 'contact.html', {'form': ContactForm(), 'success': True})
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})