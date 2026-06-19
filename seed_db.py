import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'courier_system.settings')
os.environ['USE_SQLITE'] = 'True'  # Seed the SQLite fallback database
django.setup()

from tracker.models import CustomUser, Parcel, TrackingHistory
from django.utils import timezone

def seed():
    print("Seeding database...")
    
    # 1. Create Admin
    admin_user, created = CustomUser.objects.get_or_create(
        username='admin',
        email='admin@courier.com',
        defaults={
            'name': 'System Administrator',
            'phone': '1234567890',
            'role': 'admin',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin_user.set_password('admin123')
        admin_user.save()
        print("Created Admin user: admin / admin123")
    else:
        print("Admin user already exists.")

    # 2. Create Customer
    customer_user, created = CustomUser.objects.get_or_create(
        username='customer',
        email='john@gmail.com',
        defaults={
            'name': 'John Doe',
            'phone': '9876543210',
            'role': 'customer',
        }
    )
    if created:
        customer_user.set_password('customer123')
        customer_user.save()
        print("Created Customer user: customer / customer123")
    else:
        print("Customer user already exists.")

    # 3. Create Sample Parcels
    if not Parcel.objects.filter(user=customer_user).exists():
        # Parcel 1: Delivered
        p1 = Parcel.objects.create(
            sender_name='Alice Smith',
            sender_address='789 Pine Rd, Seattle, WA',
            receiver_name='John Doe',
            receiver_address='123 Main St, New York, NY',
            weight=1.50,
            courier_type='Express',
            status='Delivered',
            user=customer_user
        )
        # Update tracking history for P1
        TrackingHistory.objects.create(parcel=p1, status='Dispatched', location='Seattle Sorting Hub')
        TrackingHistory.objects.create(parcel=p1, status='In Transit', location='Chicago Distribution Hub')
        TrackingHistory.objects.create(parcel=p1, status='Delivered', location='New York Residence (Front Door)')

        # Parcel 2: In Transit
        p2 = Parcel.objects.create(
            sender_name='John Doe',
            sender_address='123 Main St, New York, NY',
            receiver_name='Bob Jones',
            receiver_address='456 Elm St, San Francisco, CA',
            weight=4.20,
            courier_type='Standard',
            status='In Transit',
            user=customer_user
        )
        TrackingHistory.objects.create(parcel=p2, status='Dispatched', location='New York Sorting Center')

        # Parcel 3: Booked
        p3 = Parcel.objects.create(
            sender_name='John Doe',
            sender_address='123 Main St, New York, NY',
            receiver_name='Sarah Connor',
            receiver_address='555 Cyberdyne Blvd, Los Angeles, CA',
            weight=2.80,
            courier_type='Overnight',
            status='Booked',
            user=customer_user
        )

        print(f"Sample parcels seeded:")
        print(f"  1. {p1.tracking_id} - Delivered")
        print(f"  2. {p2.tracking_id} - In Transit")
        print(f"  3. {p3.tracking_id} - Booked")
    else:
        print("Sample parcels already exist.")

    print("Seeding completed successfully!")

if __name__ == '__main__':
    seed()
