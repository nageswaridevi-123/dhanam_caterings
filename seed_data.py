"""
Management command to seed initial data for Dhanam Caterings.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from catering.models import MenuCategory, Service, Testimonial, SiteStat, GalleryCategory


class Command(BaseCommand):
    help = 'Seeds initial data for Dhanam Caterings'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Menu Categories
        categories = [
            ('Breakfast', 'breakfast', 'fa-sun', 'Start your day with our delicious breakfast spreads'),
            ('Lunch', 'lunch', 'fa-utensils', 'Wholesome and flavorful lunch spreads'),
            ('Dinner', 'dinner', 'fa-moon', 'Grand dinner buffets for evening events'),
            ('Snacks', 'snacks', 'fa-cookie-bite', 'Light bites and evening snacks'),
            ('Special Menu', 'special', 'fa-star', 'Our signature chef special dishes'),
            ('Chat Stall', 'chat', 'fa-fire', 'Live chat stall with street food favorites'),
            ('Welcome Drinks', 'drinks', 'fa-glass-cheers', 'Refreshing welcome drink counters'),
        ]
        for name, slug, icon, desc in categories:
            MenuCategory.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon, 'description': desc})
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(categories)} menu categories'))

        # Services
        services = [
            ('Wedding Catering', 'fa-rings-wedding', 'Complete wedding catering from reception to dinner with traditional South Indian menus.', 'Traditional South Indian Menu,Live Counters,Dedicated Service Staff,Decorative Setup,Full Setup & Cleanup'),
            ('Corporate Events', 'fa-building', 'Professional catering for conferences, team lunches, and corporate functions.', 'Buffet & Box Lunch Options,Dietary Accommodations,Punctual Service,Custom Menus'),
            ('Birthday Parties', 'fa-birthday-cake', 'Make your birthday special with themed food setups and fun menu options.', 'Theme-based Setup,Custom Cakes Arrangement,Kids-Friendly Options,Live Counter'),
            ('Anniversary Events', 'fa-heart', 'Celebrate your special milestone with a romantic and elegant dining experience.', 'Couple\'s Table Setup,Fine Dining Menu,Flower Decoration,Personalized Service'),
            ('House Warming', 'fa-home', 'Traditional and auspicious housewarming catering with authentic home-style cooking.', 'Sadya / Feast Setup,Pooja Prasadam,Traditional Recipes,Full Home Setup'),
            ('College Events', 'fa-graduation-cap', 'Budget-friendly, energetic catering for college fests, cultural events and alumni meets.', 'High-Volume Catering,Snack Stalls,Economical Packages,Quick Service'),
            ('Social Functions', 'fa-users', 'Catering for engagement ceremonies, naming ceremonies, retirement parties and more.', 'Custom Menu Planning,Flexible Packages,Traditional & Fusion Options,Full Coordination'),
        ]
        for title, icon, desc, features in services:
            Service.objects.get_or_create(title=title, defaults={'icon': icon, 'description': desc, 'features': features})
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(services)} services'))

        # Testimonials
        testimonials = [
            ('Ramya & Karthik', 'Wedding Couple – Chennai', 5, 'Dhanam Caterings made our wedding absolutely perfect. The food was extraordinary and the service staff was so professional. All our guests were impressed!'),
            ('Mr. Suresh Kumar', 'HR Manager – TCS, Coimbatore', 5, 'We hired Dhanam for our annual corporate lunch. The food quality, variety and punctuality were top-notch. Highly recommend for corporate events.'),
            ('Priya Lakshmi', 'Birthday Celebration', 4, 'The birthday party catering was wonderful. The live chat stall was a huge hit with our guests. Everything was fresh and delicious!'),
            ('Anand & Family', 'House Warming Ceremony', 5, 'The traditional sadya they prepared for our house warming was just like home-cooked. Authentic taste, great presentation. Worth every rupee!'),
        ]
        for name, desig, rating, msg in testimonials:
            Testimonial.objects.get_or_create(name=name, defaults={'designation': desig, 'rating': rating, 'message': msg})
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(testimonials)} testimonials'))

        # Stats
        stats = [
            ('Happy Clients', '500+', 'fa-users', 1),
            ('Events Completed', '1200+', 'fa-calendar-check', 2),
            ('Years Experience', '15+', 'fa-award', 3),
            ('Expert Staff', '50+', 'fa-user-tie', 4),
        ]
        for label, value, icon, order in stats:
            SiteStat.objects.get_or_create(label=label, defaults={'value': value, 'icon': icon, 'order': order})
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(stats)} site stats'))

        # Gallery Categories
        gcats = ['Wedding', 'Corporate', 'Birthday', 'Food Spreads', 'Live Counters']
        for cat in gcats:
            GalleryCategory.objects.get_or_create(slug=cat.lower().replace(' ', '-'), defaults={'name': cat})
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(gcats)} gallery categories'))

        self.stdout.write(self.style.SUCCESS('\n✅ Seed data loaded successfully! Run: python manage.py createsuperuser'))
