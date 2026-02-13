from django.core.management.base import BaseCommand
from payments.models import MembershipPlan
from welfare.models import WelfareProgram


class Command(BaseCommand):
    help = 'Load initial data for membership plans and welfare programs'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating membership plans...'))
        
        plans = [
            {
                'name': 'Individual Membership',
                'description': 'Perfect for single members who want to be part of our community',
                'price': 50.00,
                'duration_months': 12,
                'membership_type': 'individual'
            },
            {
                'name': 'Family Membership',
                'description': 'Ideal for families - covers all family members under one membership',
                'price': 100.00,
                'duration_months': 12,
                'membership_type': 'family'
            },
            {
                'name': 'Student Membership',
                'description': 'Special discounted rate for students with valid student ID',
                'price': 25.00,
                'duration_months': 12,
                'membership_type': 'student'
            },
            {
                'name': 'Senior Membership',
                'description': 'Discounted membership for seniors (65+)',
                'price': 30.00,
                'duration_months': 12,
                'membership_type': 'senior'
            },
            {
                'name': 'Lifetime Membership',
                'description': 'One-time payment for lifetime access to all benefits',
                'price': 500.00,
                'duration_months': 1200,  # 100 years
                'membership_type': 'lifetime'
            }
        ]

        for plan_data in plans:
            plan, created = MembershipPlan.objects.get_or_create(
                name=plan_data['name'],
                defaults=plan_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {plan.name}'))
            else:
                self.stdout.write(f'- Already exists: {plan.name}')

        self.stdout.write(self.style.SUCCESS('\nCreating welfare programs...'))

        programs = [
            {
                'name': 'Emergency Financial Assistance',
                'description': 'Short-term financial support for members facing unexpected emergencies such as job loss, medical emergencies, or natural disasters.',
                'program_type': 'financial',
                'eligibility_criteria': 'Active member for at least 6 months, demonstrated financial need, emergency situation documented.'
            },
            {
                'name': 'Medical Support Fund',
                'description': 'Assistance with medical expenses not covered by insurance, including prescriptions, treatments, and medical equipment.',
                'program_type': 'medical',
                'eligibility_criteria': 'Active member, medical bills or prescriptions documented, income below threshold.'
            },
            {
                'name': 'Educational Scholarship',
                'description': 'Scholarships for members or their children pursuing higher education, vocational training, or professional development.',
                'program_type': 'education',
                'eligibility_criteria': 'Active member or child of active member, acceptance letter from educational institution, demonstrated academic merit or financial need.'
            },
            {
                'name': 'Emergency Relief Program',
                'description': 'Immediate assistance for members affected by natural disasters, fires, or other catastrophic events.',
                'program_type': 'emergency',
                'eligibility_criteria': 'Active member, documented emergency situation, immediate need for assistance.'
            },
            {
                'name': 'Counseling Services',
                'description': 'Access to professional counseling services for mental health, family issues, or crisis situations.',
                'program_type': 'counseling',
                'eligibility_criteria': 'Active member, referral from community leader or self-referral, commitment to attend sessions.'
            }
        ]

        for program_data in programs:
            program, created = WelfareProgram.objects.get_or_create(
                name=program_data['name'],
                defaults=program_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created: {program.name}'))
            else:
                self.stdout.write(f'- Already exists: {program.name}')

        self.stdout.write(self.style.SUCCESS('\n' + '='*50))
        self.stdout.write(self.style.SUCCESS('Initial data setup complete!'))
        self.stdout.write(self.style.SUCCESS('='*50))
        self.stdout.write('\nNext steps:')
        self.stdout.write('1. Log in to admin panel: http://localhost:8000/admin')
        self.stdout.write('2. Create some events')
        self.stdout.write('3. Post news articles')
        self.stdout.write('4. Test the member registration flow')
        self.stdout.write(self.style.SUCCESS('\nYour website is ready to use!'))
