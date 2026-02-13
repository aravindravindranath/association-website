"""
Quick test script to verify member registration works
Run with: python manage.py shell < test_registration.py
"""

from members.models import Member
from django.contrib.auth import authenticate

print("\n" + "="*50)
print("Testing Member Registration")
print("="*50)

# Test 1: Create a test member
print("\n1. Creating test member...")
try:
    # Delete if exists
    Member.objects.filter(username='testuser').delete()
    
    # Create new member
    member = Member.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='TestPass123!',
        first_name='Test',
        last_name='User'
    )
    print(f"✓ Created member: {member.username}")
    print(f"  - Email: {member.email}")
    print(f"  - Name: {member.get_full_name()}")
    print(f"  - Status: {member.membership_status}")
except Exception as e:
    print(f"✗ Error creating member: {e}")

# Test 2: Authenticate
print("\n2. Testing authentication...")
try:
    user = authenticate(username='testuser', password='TestPass123!')
    if user:
        print(f"✓ Authentication successful for {user.username}")
    else:
        print("✗ Authentication failed")
except Exception as e:
    print(f"✗ Error during authentication: {e}")

# Test 3: Check member count
print("\n3. Checking member count...")
try:
    count = Member.objects.count()
    print(f"✓ Total members in database: {count}")
except Exception as e:
    print(f"✗ Error counting members: {e}")

print("\n" + "="*50)
print("Test Complete!")
print("="*50)
print("\nYou can now:")
print("1. Visit http://localhost:8000/members/register/")
print("2. Try registering a new member")
print("3. Login with username: testuser, password: TestPass123!")
print("\nTo delete test user, run:")
print("python manage.py shell")
print(">>> from members.models import Member")
print(">>> Member.objects.filter(username='testuser').delete()")
print()
