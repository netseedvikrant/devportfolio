from django.shortcuts import render, redirect
from .models import ContactMessage
from .forms import ContactForm
from django.contrib import messages

def contact_view(request):
    """Handle contact form"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the message to database
            ContactMessage.objects.create(
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message']
            )
            messages.success(request, 'Your message has been sent. Thank you!')
            return redirect('contact')   # stay on same page
    else:
        form = ContactForm()
    
    return render(request, 'contact/contact.html', {'form': form})
