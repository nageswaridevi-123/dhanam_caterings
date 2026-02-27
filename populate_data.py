"""
Management command to populate the database with initial sample data.
Run with: python manage.py populate_data
"""

from django.core.management.base import BaseCommand
from catering.models import MenuCategory, MenuItem, Service, Testimonial


class Command(BaseCommand):
    help = 'Populate database with initial sample data for Dhanam Caterings'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating menu categories...')

        # Menu Categories
        categories_data = [
            {'name': 'Breakfast', 'slug': 'breakfast', 'category_type': 'breakfast', 'icon': '🌅', 'order': 1},
            {'name': 'Lunch', 'slug': 'lunch', 'category_type': 'lunch', 'icon': '🍛', 'order': 2},
            {'name': 'Dinner', 'slug': 'dinner', 'category_type': 'dinner', 'icon': '🌙', 'order': 3},
            {'name': 'Snacks', 'slug': 'snacks', 'category_type': 'snacks', 'icon': '🥟', 'order': 4},
            {'name': 'Special Menu', 'slug': 'special-menu', 'category_type': 'special', 'icon': '⭐', 'order': 5},
            {'name': 'Chat Stall', 'slug': 'chat-stall', 'category_type': 'chat', 'icon': '🌮', 'order': 6},
            {'name': 'Welcome Drinks', 'slug': 'welcome-drinks', 'category_type': 'drinks', 'icon': '🥤', 'order': 7},
        ]

        for cat_data in categories_data:
            cat, created = MenuCategory.objects.get_or_create(slug=cat_data['slug'], defaults=cat_data)
            if created:
                self.stdout.write(f'  Created category: {cat.name}')

        # Sample Menu Items
        breakfast = MenuCategory.objects.get(slug='breakfast')
        lunch = MenuCategory.objects.get(slug='lunch')
        dinner = MenuCategory.objects.get(slug='dinner')
        snacks = MenuCategory.objects.get(slug='snacks')
        drinks = MenuCategory.objects.get(slug='welcome-drinks')

        items = [
            # Breakfast
            (breakfast, 'Idli Sambar', True, True),
            (breakfast, 'Masala Dosa', True, True),
            (breakfast, 'Pongal', True, True),
            (breakfast, 'Poori Bhaji', True, True),
            # Lunch
            (lunch, 'Rice & Sambar', True, True),
            (lunch, 'Rasam Rice', True, False),
            (lunch, 'Curd Rice', True, False),
            (lunch, 'Parotta Kurma', True, True),
            (lunch, 'Chicken Biryani', False, True),
            (lunch, 'Mutton Biryani', False, False),
            # Dinner
            (dinner, 'Chapati & Dal', True, True),
            (dinner, 'Veg Fried Rice', True, True),
            (dinner, 'Paneer Butter Masala', True, False),
            # Snacks
            (snacks, 'Samosa', True, True),
            (snacks, 'Vada', True, True),
            (snacks, 'Bondas', True, True),
            # Drinks
            (drinks, 'Fresh Lime Juice', True, True),
            (drinks, 'Rose Milk', True, True),
            (drinks, 'Buttermilk', True, False),
            (drinks, 'Coconut Water', True, False),
        ]

        for cat, name, is_veg, is_featured in items:
            obj, created = MenuItem.objects.get_or_create(
                category=cat, name=name,
                defaults={'is_veg': is_veg, 'is_featured': is_featured}
            )
            if created:
                self.stdout.write(f'  Created item: {name}')

        # Services
        self.stdout.write('Creating services...')
        services = [
            {
                'name': 'Wedding Catering', 'slug': 'wedding-catering', 'icon': '💍',
                'short_description': 'Make your wedding feast unforgettable',
                'description': 'We specialize in traditional South Indian wedding spreads with multiple courses, live counter setups, and attentive service to make your special day truly memorable.',
                'features': 'Traditional banana leaf service\nMultiple course meals\nLive counter stalls\nBridal party special menu\nComplete setup and cleanup',
                'is_active': True, 'is_featured': True, 'order': 1
            },
            {
                'name': 'Corporate Events', 'slug': 'corporate-events', 'icon': '🏢',
                'short_description': 'Professional catering for business events',
                'description': 'Elevate your corporate events with our professional catering services. From board meetings to large conferences, we provide timely, hygienic, and delicious food.',
                'features': 'Buffet and plated service\nPackaged lunch boxes\nCoffee break snacks\nCustomizable menus\nOn-time guaranteed delivery',
                'is_active': True, 'order': 2
            },
            {
                'name': 'Birthday Parties', 'slug': 'birthday-parties', 'icon': '🎂',
                'short_description': 'Make every birthday extra special',
                'description': 'From kids birthday bashes to milestone adult celebrations, our catering transforms any birthday into a feast worth remembering.',
                'features': 'Fun themed food setups\nCustom cake coordination\nSnacks and desserts\nGames food station\nKid-friendly menu options',
                'is_active': True, 'order': 3
            },
            {
                'name': 'Anniversary Events', 'slug': 'anniversary-events', 'icon': '💑',
                'short_description': 'Celebrate love with perfect dining',
                'description': 'Honor your milestones with elegant dining experiences crafted to match the significance of the occasion.',
                'features': 'Romantic dinner setups\nSpecial occasion desserts\nFloral food arrangements\nPersonalized menu\nIntimate to large gatherings',
                'is_active': True, 'order': 4
            },
            {
                'name': 'House Warming', 'slug': 'house-warming', 'icon': '🏠',
                'short_description': 'Auspicious feasts for new beginnings',
                'description': 'Begin your new home journey with an auspicious and delicious feast. We offer traditional griha pravesh menus perfect for housewarming ceremonies.',
                'features': 'Traditional puja thali\nAuspicious sweets\nSadhya style service\nFull course traditional meal\nSetup and cleanup included',
                'is_active': True, 'order': 5
            },
            {
                'name': 'College Events', 'slug': 'college-events', 'icon': '🎓',
                'short_description': 'Budget-friendly catering for students',
                'description': 'Large-scale catering solutions for college festivals, farewell parties, cultural programs, and other academic events at student-friendly prices.',
                'features': 'Large quantity catering\nAffordable pricing\nQuick service\nVariety of cuisines\nStall-style and buffet',
                'is_active': True, 'order': 6
            },
            {
                'name': 'Social Functions', 'slug': 'social-functions', 'icon': '🎊',
                'short_description': 'All social occasions covered',
                'description': 'From naming ceremonies to engagements, retirement parties to family reunions — we cater for every social occasion with equal care and quality.',
                'features': 'All occasion expertise\nFlexible guest count\nCustom menu planning\nDecoration coordination\nFull event management',
                'is_active': True, 'order': 7
            },
        ]
        for svc_data in services:
            svc, created = Service.objects.get_or_create(slug=svc_data['slug'], defaults=svc_data)
            if created:
                self.stdout.write(f'  Created service: {svc.name}')

        # Sample Testimonials
        self.stdout.write('Creating testimonials...')
        testimonials = [
            {
                'client_name': 'Priya & Rajan Kumar', 'event_type': 'Wedding Reception',
                'message': 'Dhanam Caterings made our wedding truly special! The food was absolutely divine and all our 500 guests were thoroughly impressed. The team was professional, on time, and the setup was beautiful.',
                'rating': 5, 'is_featured': True, 'order': 1
            },
            {
                'client_name': 'Rajesh Murugan', 'event_type': 'Corporate Event',
                'message': 'We hired Dhanam Caterings for our annual company day. Excellent quality food, perfectly timed service, and very professional team. Will definitely hire again!',
                'rating': 5, 'is_featured': True, 'order': 2
            },
            {
                'client_name': 'Lakshmi Sundaram', 'event_type': 'House Warming',
                'message': 'The traditional sadhya was exactly what we wanted for our griha pravesh. Authentic flavors and everything was fresh. Our family loved every item on the menu.',
                'rating': 5, 'is_featured': True, 'order': 3
            },
            {
                'client_name': 'Karthik Anand', 'event_type': 'Birthday Party',
                'message': 'Ordered catering for my son\'s birthday party. The kids loved the food and the live snack counter was a huge hit! Very organized team and excellent taste.',
                'rating': 4, 'is_featured': True, 'order': 4
            },
        ]
        for tdata in testimonials:
            t, created = Testimonial.objects.get_or_create(client_name=tdata['client_name'], defaults=tdata)
            if created:
                self.stdout.write(f'  Created testimonial: {t.client_name}')

        self.stdout.write(self.style.SUCCESS('\n✅ Initial data populated successfully!'))
        self.stdout.write('Now create a superuser: python manage.py createsuperuser')

