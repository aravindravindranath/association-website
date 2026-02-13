from django.core.management.base import BaseCommand
from members.models import Member
from django.utils import timezone


class Command(BaseCommand):
    help = 'Activate pending members'

    def add_arguments(self, parser):
        parser.add_argument(
            '--all',
            action='store_true',
            help='Activate all pending members',
        )
        parser.add_argument(
            '--username',
            type=str,
            help='Activate specific member by username',
        )

    def handle(self, *args, **options):
        if options['all']:
            # Activate all pending members
            pending_members = Member.objects.filter(membership_status='pending')
            count = pending_members.count()
            
            if count == 0:
                self.stdout.write(self.style.WARNING('No pending members found.'))
                return
            
            # Update all to active
            pending_members.update(
                membership_status='active',
                membership_start_date=timezone.now().date()
            )
            
            self.stdout.write(self.style.SUCCESS(f'✓ Activated {count} member(s)'))
            
            # List activated members
            for member in pending_members:
                self.stdout.write(f'  - {member.get_full_name()} ({member.username})')
        
        elif options['username']:
            # Activate specific member
            username = options['username']
            try:
                member = Member.objects.get(username=username)
                
                if member.membership_status == 'active':
                    self.stdout.write(self.style.WARNING(f'{member.get_full_name()} is already active.'))
                    return
                
                member.membership_status = 'active'
                member.membership_start_date = timezone.now().date()
                member.save()
                
                self.stdout.write(self.style.SUCCESS(f'✓ Activated {member.get_full_name()} ({member.username})'))
            
            except Member.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'Member with username "{username}" not found.'))
        
        else:
            # Show pending members
            pending_members = Member.objects.filter(membership_status='pending')
            
            if pending_members.count() == 0:
                self.stdout.write(self.style.SUCCESS('No pending members. All members are activated!'))
                return
            
            self.stdout.write(self.style.WARNING(f'Found {pending_members.count()} pending member(s):'))
            self.stdout.write('')
            
            for member in pending_members:
                self.stdout.write(f'  Username: {member.username}')
                self.stdout.write(f'  Name: {member.get_full_name()}')
                self.stdout.write(f'  Email: {member.email}')
                self.stdout.write(f'  Registered: {member.created_at.strftime("%Y-%m-%d")}')
                self.stdout.write('')
            
            self.stdout.write('To activate members:')
            self.stdout.write('  All: python manage.py activate_members --all')
            self.stdout.write('  One: python manage.py activate_members --username <username>')
