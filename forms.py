"""
Forms for Dhanam Caterings.
Handles contact form, booking form, and availability check.
"""

from django import forms
from django.utils import timezone
from .models import Booking, ContactMessage


class BookingAvailabilityForm(forms.Form):
    """Simple form to check if a date is available."""
    event_date = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
            'min': str(timezone.now().date()),
        }),
        label='Select Event Date'
    )


class BookingForm(forms.ModelForm):
    """Full booking form with all event details."""
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'event_type', 'event_date', 'guest_count', 'venue', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'event_type': forms.Select(attrs={'class': 'form-control'}),
            'event_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'min': str(timezone.now().date()),
            }),
            'guest_count': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Number of Guests', 'min': 1}),
            'venue': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Venue Address (optional)'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Special requirements...'}),
        }

    def clean_event_date(self):
        date = self.cleaned_data['event_date']
        if date < timezone.now().date():
            raise forms.ValidationError("Event date cannot be in the past.")
        return date


class ContactForm(forms.ModelForm):
    """Contact page enquiry form."""
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email Address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your message...'}),
        }

