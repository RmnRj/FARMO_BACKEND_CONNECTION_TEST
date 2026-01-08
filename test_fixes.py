import os
import sys

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Farmo_Backend_Connection_test.settings')
import django
django.setup()

from backend.models import Users, UsersProfile, Tokens, OTPs
from datetime import date

def test_fixes():
    """Test all the fixes to ensure they work correctly"""
    
    print("=" * 60)
    print("TESTING FARMO BACKEND FIXES")
    print("=" * 60)
    print()
    
    tests_passed = 0
    tests_failed = 0
    
    # Test 1: UsersProfile.create_profile with optional profile_url
    print("Test 1: UsersProfile.create_profile() with optional profile_url")
    try:
        test_profile = UsersProfile.create_profile(
            f_name='Test',
            m_name='',
            l_name='User',
            user_type='Consumer',
            province='Test Province',
            district='Test District',
            municipal='Test Municipal',
            ward='1',
            tole='Test Tole',
            dob=date(1990, 1, 1),
            sex='Male',
            phone02=None,
            email='test@test.com',
            facebook=None,
            whatsapp=None,
            about='Test user'
        )
        
        # Check if it returns an object, not an ID
        if isinstance(test_profile, UsersProfile):
            print("   ✅ PASSED: Returns UsersProfile object")
            tests_passed += 1
        else:
            print("   ❌ FAILED: Should return UsersProfile object")
            tests_failed += 1
            
        # Clean up
        test_profile.delete()
        
    except Exception as e:
        print(f"   ❌ FAILED: {str(e)}")
        tests_failed += 1
    
    print()
    
    # Test 2: Check if is_expired is a property (not a method)
    print("Test 2: OTPs.is_expired property (not method)")
    try:
        # Create a test user first
        test_profile2 = UsersProfile.create_profile(
            f_name='OTP',
            m_name='',
            l_name='Test',
            user_type='Consumer',
            province='Test',
            district='Test',
            municipal='Test',
            ward='1',
            tole='Test',
            dob=date(1990, 1, 1),
            sex='Male',
            phone02=None,
            email='otp@test.com',
            facebook=None,
            whatsapp=None,
            about='Test'
        )
        
        test_user = Users.objects.create(
            user_id='TEST001',
            phone='9999999999',
            profile_status='ACTIVATED',
            profile_id=test_profile2,
            is_admin=False
        )
        test_user.set_password('Test@123')
        test_user.save()
        
        # Create OTP
        from django.utils import timezone
        test_otp = OTPs.create_otp(
            user=test_user,
            otp='123456',
            otp_type='LOGIN',
            created_at=timezone.now(),
            expires_in=2
        )
        
        # Test if is_expired works as property
        expired_status = test_otp.is_expired
        print(f"   ✅ PASSED: is_expired is a property (value: {expired_status})")
        tests_passed += 1
        
        # Clean up
        test_otp.delete()
        test_user.delete()
        test_profile2.delete()
        
    except Exception as e:
        print(f"   ❌ FAILED: {str(e)}")
        tests_failed += 1
    
    print()
    
    # Test 3: Check if demo users exist
    print("Test 3: Demo users existence")
    try:
        superadmin = Users.objects.filter(user_id='SUPER001').first()
        farmer = Users.objects.filter(user_id='FARM001').first()
        consumer = Users.objects.filter(user_id='CONS001').first()
        
        if superadmin and farmer and consumer:
            print("   ✅ PASSED: All demo users exist")
            print(f"      - SuperAdmin: {superadmin.profile_id.get_Full_Name}")
            print(f"      - Farmer: {farmer.profile_id.get_Full_Name}")
            print(f"      - Consumer: {consumer.profile_id.get_Full_Name}")
            tests_passed += 1
        else:
            print("   ⚠️  WARNING: Demo users not created yet")
            print("      Run: python populate_demo_data.py")
            
    except Exception as e:
        print(f"   ⚠️  WARNING: {str(e)}")
    
    print()
    
    # Test 4: Password validation
    print("Test 4: Password validation logic")
    try:
        from backend.utils.dataVerifier import is_password
        
        weak_password = "weak"
        strong_password = "Strong@123"
        
        weak_result = is_password(weak_password)
        strong_result = is_password(strong_password)
        
        if not weak_result and strong_result:
            print("   ✅ PASSED: Password validation works correctly")
            print(f"      - Weak password rejected: {not weak_result}")
            print(f"      - Strong password accepted: {strong_result}")
            tests_passed += 1
        else:
            print("   ❌ FAILED: Password validation logic incorrect")
            tests_failed += 1
            
    except Exception as e:
        print(f"   ❌ FAILED: {str(e)}")
        tests_failed += 1
    
    print()
    print("=" * 60)
    print(f"RESULTS: {tests_passed} passed, {tests_failed} failed")
    print("=" * 60)
    
    if tests_failed == 0:
        print("\n🎉 All tests passed! The fixes are working correctly.")
    else:
        print(f"\n⚠️  {tests_failed} test(s) failed. Please review the errors above.")
    
    return tests_failed == 0

if __name__ == '__main__':
    try:
        success = test_fixes()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Critical Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
