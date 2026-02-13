from django.core.management.base import BaseCommand
from members.models import Member
from django.contrib.auth import authenticate


class Command(BaseCommand):
    help = 'Test member registration functionality'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('Testing Member Registration'))
        self.stdout.write(self.style.SUCCESS('='*50))

        # Test 1: Create a test member
        self.stdout.write('\n1. Creating test member...')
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
            self.stdout.write(self.style.SUCCESS(f'✓ Created member: {member.username}'))
            self.stdout.write(f'  - Email: {member.email}')
            self.stdout.write(f'  - Name: {member.get_full_name()}')
            self.stdout.write(f'  - Status: {member.membership_status}')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Error creating member: {e}'))
            return

        # Test 2: Authenticate
        self.stdout.write('\n2. Testing authentication...')
        try:
            user = authenticate(username='testuser', password='TestPass123!')
            if user:
                self.stdout.write(self.style.SUCCESS(f'✓ Authentication successful for {user.username}'))
            else:
                self.stdout.write(self.style.ERROR('✗ Authentication failed'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Error during authentication: {e}'))

        # Test 3: Check member count
        self.stdout.write('\n3. Checking member count...')
        try:
            count = Member.objects.count()
            self.stdout.write(self.style.SUCCESS(f'✓ Total members in database: {count}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Error counting members: {e}'))

        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('Test Complete!'))
        self.stdout.write(self.style.SUCCESS('='*50))
        self.stdout.write('\nYou can now:')
        self.stdout.write('1. Visit http://localhost:8000/members/register/')
        self.stdout.write('2. Try registering a new member')
        self.stdout.write('3. Login with username: testuser, password: TestPass123!')
        self.stdout.write('\nTo delete test user:')
        self.stdout.write('python manage.py shell')
        self.stdout.write('>>> from members.models import Member')
        self.stdout.write('>>> Member.objects.filter(username="testuser").delete()')
