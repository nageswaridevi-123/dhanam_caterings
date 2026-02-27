"""
URL patterns for Dhanam Caterings app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('menu/', views.MenuView.as_view(), name='menu'),
    path('gallery/', views.GalleryView.as_view(), name='gallery'),
    path('services/', views.ServicesView.as_view(), name='services'),
    path('testimonials/', views.TestimonialsView.as_view(), name='testimonials'),
    path('booking/', views.BookingView.as_view(), name='booking'),
    path('booking/success/', views.BookingSuccessView.as_view(), name='booking_success'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    # AJAX endpoint for date availability check
    path('check-availability/', views.CheckAvailabilityView.as_view(), name='check_availability'),
]

