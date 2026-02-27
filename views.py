from django.shortcuts import render

# Create your views here.
"""
Views for Dhanam Caterings.
All class-based views following Django best practices.
"""

from django.views.generic import TemplateView, ListView, DetailView, FormView, View
from django.http import JsonResponse
from django.contrib import messages
from django.shortcuts import redirect, render
from django.core.mail import send_mail
from django.conf import settings

from .models import (
    MenuCategory, MenuItem, GalleryImage, GalleryCategory,
    Service, Testimonial, Booking, ContactMessage, SiteStat
)
from .forms import BookingForm, ContactForm, BookingAvailabilityForm


# ─────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────
# ─────────────────────────────────────────
# HOME PAGE
# ─────────────────────────────────────────

class HomeView(TemplateView):
    """
    Home page: hero, stats, featured gallery,
    testimonials and availability checker.
    """
    template_name = 'catering/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['featured_gallery'] = GalleryImage.objects.filter(is_featured=True)[:8]
        context['featured_menu'] = MenuItem.objects.filter(is_featured=True, is_available=True)[:6]
        context['testimonials'] = Testimonial.objects.filter(is_featured=True)[:6]
        context['stats'] = SiteStat.objects.all()
        context['services'] = Service.objects.filter(is_featured=True)[:6]
        context['availability_form'] = BookingAvailabilityForm()

        # ✅ Default services if DB empty
        context['default_services'] = [
            "wedding",
            "corporate",
            "birthday",
            "anniversary",
            "housewarming",
            "college"
        ]

        return context

# ─────────────────────────────────────────
# ABOUT PAGE
# ─────────────────────────────────────────

class AboutView(TemplateView):
    template_name = 'catering/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['stats'] = SiteStat.objects.all()
        return context


# ─────────────────────────────────────────
# MENU
# ─────────────────────────────────────────

class MenuView(TemplateView):
    """Full menu with all categories displayed via tabs."""
    template_name = 'catering/menu.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Prefetch items for each category in a single query
        context['categories'] = MenuCategory.objects.prefetch_related('items').all()
        return context


# ─────────────────────────────────────────
# GALLERY
# ─────────────────────────────────────────

class GalleryView(TemplateView):
    template_name = 'catering/gallery.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['gallery_categories'] = GalleryCategory.objects.all()
        context['images'] = GalleryImage.objects.select_related('category').all()
        return context


# ─────────────────────────────────────────
# SERVICES
# ─────────────────────────────────────────

class ServicesView(TemplateView):
    template_name = 'catering/services.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['services'] = Service.objects.all()

        # ✅ Default services if DB empty
        context['default_services'] = [
            "Wedding Catering",
            "Corporate Events",
            "Birthday Parties",
            "Anniversary Events",
            "House Warming",
            "College Events",
            "Social Functions"
        ]

        return context
# ─────────────────────────────────────────
# TESTIMONIALS
# ─────────────────────────────────────────

class TestimonialsView(TemplateView):
    template_name = 'catering/testimonials.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['testimonials'] = Testimonial.objects.all()
        return context


# ─────────────────────────────────────────
# BOOKING
# ─────────────────────────────────────────

class BookingView(View):
    """
    Handles booking form display (GET) and submission (POST).
    """
    template_name = 'catering/booking.html'

    def get(self, request):
        form = BookingForm()
        # Pre-fill date if passed from availability checker
        initial_date = request.GET.get('date')
        if initial_date:
            form = BookingForm(initial={'event_date': initial_date})
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = BookingForm(request.POST)
        if form.is_valid():
            event_date = form.cleaned_data['event_date']
            # Check if date is already fully booked
            existing = Booking.objects.filter(
                event_date=event_date,
                status__in=['pending', 'confirmed']
            ).count()

            # Limit: max 2 bookings per day (adjust as needed)
            MAX_BOOKINGS_PER_DAY = 2
            if existing >= MAX_BOOKINGS_PER_DAY:
                messages.error(
                    request,
                    f'Sorry! {event_date.strftime("%B %d, %Y")} is fully booked. Please choose another date.'
                )
                return render(request, self.template_name, {'form': form})

            booking = form.save()
            # Send confirmation email (silently fail if email not configured)
            try:
                send_mail(
                    subject=f'Booking Confirmation - Dhanam Caterings',
                    message=f'Dear {booking.name},\n\nYour booking for {booking.event_type} on {booking.event_date} has been received.\nWe will confirm shortly.\n\nDhanam Caterings',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[booking.email],
                    fail_silently=True,
                )
            except Exception:
                pass

            messages.success(
                request,
                f'Booking request submitted successfully! We will contact you at {booking.phone} shortly.'
            )
            return redirect('booking_success')
        return render(request, self.template_name, {'form': form})


class CheckAvailabilityView(View):
    """
    AJAX endpoint: returns JSON with date availability.
    Called by JS on home page and booking page.
    """
    def get(self, request):
        date_str = request.GET.get('date')
        if not date_str:
            return JsonResponse({'error': 'No date provided'}, status=400)

        from datetime import date as dt
        try:
            from datetime import datetime
            check_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return JsonResponse({'error': 'Invalid date format'}, status=400)

        if check_date < dt.today():
            return JsonResponse({'available': False, 'message': 'Date is in the past.'})

        MAX_BOOKINGS_PER_DAY = 2
        existing_count = Booking.objects.filter(
            event_date=check_date,
            status__in=['pending', 'confirmed']
        ).count()

        if existing_count >= MAX_BOOKINGS_PER_DAY:
            return JsonResponse({
                'available': False,
                'message': f'❌ Sorry! {check_date.strftime("%B %d, %Y")} is already booked. Please choose another date.'
            })
        else:
            return JsonResponse({
                'available': True,
                'message': f'✅ {check_date.strftime("%B %d, %Y")} is available! Book now.',
                'redirect': f'/booking/?date={date_str}'
            })


class BookingSuccessView(TemplateView):
    template_name = 'catering/booking_success.html'


# ─────────────────────────────────────────
# CONTACT
# ─────────────────────────────────────────

class ContactView(View):
    template_name = 'catering/contact.html'

    def get(self, request):
        form = ContactForm()
        return render(request, self.template_name, {
            'form': form,
            'whatsapp_number': settings.WHATSAPP_NUMBER,
        })

    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            # Email the message to admin
            try:
                send_mail(
                    subject=f'New Enquiry: {contact.subject}',
                    message=f'From: {contact.name} ({contact.email})\nPhone: {contact.phone}\n\n{contact.message}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_EMAIL],
                    fail_silently=True,
                )
            except Exception:
                pass
            messages.success(request, 'Thank you! Your message has been sent. We will reply soon.')
            return redirect('contact')
        return render(request, self.template_name, {
            'form': form,
            'whatsapp_number': settings.WHATSAPP_NUMBER,
        })

