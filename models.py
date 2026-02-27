from django.db import models

# Create your models here.
"""
Models for Dhanam Caterings website.
Defines database structure for all content.
"""

from django.db import models
from django.utils import timezone


# ─────────────────────────────────────────
# MENU
# ─────────────────────────────────────────

class MenuCategory(models.Model):
    """Categories like Breakfast, Lunch, Dinner, etc."""
    CATEGORY_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snacks', 'Snacks'),
        ('special', 'Special Menu'),
        ('chat', 'Chat Stall'),
        ('drinks', 'Welcome Drinks'),
    ]
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, default='fa-utensils', help_text='FontAwesome icon class')
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = 'Menu Categories'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    """Individual food items within a category."""
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    image = models.ImageField(upload_to='menu/', blank=True, null=True)
    is_veg = models.BooleanField(default=True, help_text='Vegetarian item?')
    is_featured = models.BooleanField(default=False, help_text='Show on home page?')
    is_available = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} ({self.category.name})"


# ─────────────────────────────────────────
# GALLERY
# ─────────────────────────────────────────

class GalleryCategory(models.Model):
    """Gallery filter categories."""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = 'Gallery Categories'

    def __str__(self):
        return self.name


class GalleryImage(models.Model):
    """Gallery images with category tagging."""
    category = models.ForeignKey(GalleryCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='images')
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False, help_text='Show on home page?')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-uploaded_at']

    def __str__(self):
        return self.title or f"Image {self.pk}"


# ─────────────────────────────────────────
# SERVICES
# ─────────────────────────────────────────

class Service(models.Model):
    """Catering services offered."""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='fa-concierge-bell', help_text='FontAwesome icon class')
    image = models.ImageField(upload_to='services/', blank=True, null=True)
    features = models.TextField(blank=True, help_text='Comma-separated list of features')
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_features_list(self):
        """Return features as a Python list."""
        if self.features:
            return [f.strip() for f in self.features.split(',') if f.strip()]
        return []


# ─────────────────────────────────────────
# TESTIMONIALS
# ─────────────────────────────────────────

class Testimonial(models.Model):
    """Customer reviews and ratings."""
    RATING_CHOICES = [(i, f'{i} Star{"s" if i > 1 else ""}') for i in range(1, 6)]

    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=150, blank=True, help_text='e.g. Bride, Corporate Manager')
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    is_featured = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.rating}★"

    def get_star_range(self):
        """Returns range for star rendering in templates."""
        return range(self.rating)

    def get_empty_star_range(self):
        return range(5 - self.rating)


# ─────────────────────────────────────────
# BOOKING SYSTEM
# ─────────────────────────────────────────

class Booking(models.Model):
    """Event booking records."""
    EVENT_TYPES = [
        ('wedding', 'Wedding'),
        ('corporate', 'Corporate Event'),
        ('birthday', 'Birthday Party'),
        ('anniversary', 'Anniversary'),
        ('housewarming', 'House Warming'),
        ('college', 'College Event'),
        ('social', 'Social Function'),
        ('other', 'Other'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    # Contact details
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    # Event details
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES)
    event_date = models.DateField()
    guest_count = models.PositiveIntegerField(help_text='Approximate number of guests')
    venue = models.CharField(max_length=300, blank=True)
    message = models.TextField(blank=True, help_text='Special requirements or notes')

    # Admin management
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    admin_notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.event_type} on {self.event_date}"


# ─────────────────────────────────────────
# CONTACT MESSAGES
# ─────────────────────────────────────────

class ContactMessage(models.Model):
    """Messages from the contact form."""
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


# ─────────────────────────────────────────
# SITE STATS (for counters)
# ─────────────────────────────────────────

class SiteStat(models.Model):
    """Editable statistics shown on home page."""
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=20, help_text='e.g. 500, 15+, 1000+')
    icon = models.CharField(max_length=50, default='fa-star')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.label}: {self.value}"

