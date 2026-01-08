import os
import sys
import django
from datetime import date

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Farmo_Backend_Connection_test.settings')
django.setup()

from django.utils import timezone
from backend.models import Users, UsersProfile

def create_demo_users():
    """Create demo users if database is empty"""
    
    # Check if any users exist
    if Users.objects.exists():
        print('⚠️  Users already exist in database. Skipping demo data creation.')
        return False

    demo_users = []
    
    print('Creating demo users...\n')
    
    # Create SuperAdmin
    print('1. Creating SuperAdmin...')
    superadmin_profile = UsersProfile.create_profile(
        f_name='Super',
        m_name='',
        l_name='Admin',
        user_type='SuperAdmin',
        province='Bagmati',
        district='Kathmandu',
        municipal='Kathmandu Metropolitan',
        ward='1',
        tole='Thamel',
        dob=date(1990, 1, 1),
        sex='Male',
        phone02=None,
        email='superadmin@farmo.com',
        facebook=None,
        whatsapp=None,
        about='System SuperAdmin'
    )
    
    superadmin = Users.objects.create(
        user_id='SUPER001',
        phone='9841000001',
        profile_status='ACTIVATED',
        profile_id=superadmin_profile,
        is_admin=True
    )
    superadmin.set_password('SuperAdmin@123')
    superadmin.save()
    
    demo_users.append({
        'user_id': 'SUPER001',
        'password': 'SuperAdmin@123',
        'phone': '9841000001',
        'email': 'superadmin@farmo.com',
        'name': 'Super Admin',
        'type': 'SuperAdmin'
    })
    print('   ✓ SuperAdmin created')

    # Create Farmer
    print('2. Creating Farmer...')
    farmer_profile = UsersProfile.create_profile(
        f_name='Ram',
        m_name='Bahadur',
        l_name='Thapa',
        user_type='Farmer',
        province='Gandaki',
        district='Kaski',
        municipal='Pokhara Metropolitan',
        ward='5',
        tole='Lakeside',
        dob=date(1985, 5, 15),
        sex='Male',
        phone02='9841000012',
        email='ram.farmer@farmo.com',
        facebook='ram.thapa.farmer',
        whatsapp='9841000011',
        about='Organic vegetable farmer'
    )
    
    farmer = Users.objects.create(
        user_id='FARM001',
        phone='9841000011',
        profile_status='ACTIVATED',
        profile_id=farmer_profile,
        is_admin=False
    )
    farmer.set_password('Farmer@123')
    farmer.save()
    
    demo_users.append({
        'user_id': 'FARM001',
        'password': 'Farmer@123',
        'phone': '9841000011',
        'email': 'ram.farmer@farmo.com',
        'name': 'Ram Bahadur Thapa',
        'type': 'Farmer'
    })
    print('   ✓ Farmer created')

    # Create Consumer
    print('3. Creating Consumer...')
    consumer_profile = UsersProfile.create_profile(
        f_name='Sita',
        m_name='',
        l_name='Sharma',
        user_type='Consumer',
        province='Bagmati',
        district='Lalitpur',
        municipal='Lalitpur Metropolitan',
        ward='3',
        tole='Patan Dhoka',
        dob=date(1992, 8, 20),
        sex='Female',
        phone02=None,
        email='sita.consumer@farmo.com',
        facebook='sita.sharma.consumer',
        whatsapp='9841000021',
        about='Health conscious consumer'
    )
    
    consumer = Users.objects.create(
        user_id='CONS001',
        phone='9841000021',
        profile_status='ACTIVATED',
        profile_id=consumer_profile,
        is_admin=False
    )
    consumer.set_password('Consumer@123')
    consumer.save()
    
    demo_users.append({
        'user_id': 'CONS001',
        'password': 'Consumer@123',
        'phone': '9841000021',
        'email': 'sita.consumer@farmo.com',
        'name': 'Sita Sharma',
        'type': 'Consumer'
    })
    print('   ✓ Consumer created')

    # Save details to txt file
    print('\nSaving credentials to demo_users.txt...')
    txt_content = "FARMO DEMO USERS\n"
    txt_content += "=" * 50 + "\n\n"
    txt_content += f"Created on: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    for user in demo_users:
        txt_content += f"User Type: {user['type']}\n"
        txt_content += f"User ID: {user['user_id']}\n"
        txt_content += f"Password: {user['password']}\n"
        txt_content += f"Phone: {user['phone']}\n"
        txt_content += f"Email: {user['email']}\n"
        txt_content += f"Name: {user['name']}\n"
        txt_content += "-" * 30 + "\n\n"
    
    txt_content += "NOTES:\n"
    txt_content += "- All users are activated and ready to use\n"
    txt_content += "- SuperAdmin can create other admins and manage all users\n"
    txt_content += "- Farmer can list and manage agricultural products\n"
    txt_content += "- Consumer can browse and purchase products\n"
    txt_content += "- Use these credentials for testing the application\n"

    # Write to file
    with open('demo_users.txt', 'w', encoding='utf-8') as f:
        f.write(txt_content)

    print(f'\n✅ Successfully created {len(demo_users)} demo users!')
    print('📄 Details saved to demo_users.txt')
    return True

if __name__ == '__main__':
    try:
        create_demo_users()
    except Exception as e:
        print(f'\nError: {str(e)}')
        import traceback
        traceback.print_exc()
        sys.exit(1)
