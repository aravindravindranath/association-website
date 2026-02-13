from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .forms import MemberRegistrationForm, MemberLoginForm, MemberProfileForm
from .models import Member


def register(request):
    if request.method == 'POST':
        form = MemberRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Your account is pending approval. You will be notified once approved.')
            login(request, user)
            return redirect('members:edit_profile')
    else:
        form = MemberRegistrationForm()
    return render(request, 'members/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = MemberLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                return redirect('home')
    else:
        form = MemberLoginForm()
    return render(request, 'members/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def profile(request):
    return render(request, 'members/profile.html', {'member': request.user})


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = MemberProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('members:profile')
    else:
        form = MemberProfileForm(instance=request.user)
    return render(request, 'members/edit_profile.html', {'form': form})


@login_required
def member_directory(request):
    # Show all active users (is_active=True) regardless of membership status
    # This includes pending, active, and other statuses
    members = Member.objects.filter(is_active=True).exclude(is_staff=True, is_superuser=True)
    return render(request, 'members/directory.html', {'members': members})


@staff_member_required
def pending_approvals(request):
    """View for admins to see and approve pending member registrations"""
    pending_members = Member.objects.filter(
        membership_status='pending',
        is_active=True
    ).order_by('-created_at')
    
    context = {
        'pending_members': pending_members,
        'pending_count': pending_members.count()
    }
    return render(request, 'members/pending_approvals.html', context)


@staff_member_required
def approve_member(request, member_id):
    """Approve a pending member"""
    member = get_object_or_404(Member, id=member_id)
    
    if member.membership_status == 'pending':
        member.membership_status = 'active'
        member.membership_start_date = timezone.now().date()
        member.save()
        
        # Send approval email (if email is configured)
        try:
            send_mail(
                subject='Membership Approved - Community Association',
                message=f'Dear {member.get_full_name()},\n\n'
                        f'Your membership has been approved! You now have full access to all member features.\n\n'
                        f'Welcome to our community!\n\n'
                        f'Best regards,\n'
                        f'Community Association Team',
                from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@example.com',
                recipient_list=[member.email],
                fail_silently=True,
            )
        except Exception:
            pass  # Email sending is optional
        
        messages.success(request, f'Successfully approved {member.get_full_name()}!')
    else:
        messages.warning(request, f'{member.get_full_name()} is already {member.get_membership_status_display()}.')
    
    return redirect('members:pending_approvals')


@staff_member_required
def reject_member(request, member_id):
    """Reject a pending member"""
    member = get_object_or_404(Member, id=member_id)
    
    if member.membership_status == 'pending':
        member.membership_status = 'inactive'
        member.save()
        
        # Send rejection email (if email is configured)
        try:
            send_mail(
                subject='Membership Application - Community Association',
                message=f'Dear {member.get_full_name()},\n\n'
                        f'Thank you for your interest in joining our community. '
                        f'Unfortunately, we are unable to approve your membership at this time.\n\n'
                        f'If you have any questions, please contact us.\n\n'
                        f'Best regards,\n'
                        f'Community Association Team',
                from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@example.com',
                recipient_list=[member.email],
                fail_silently=True,
            )
        except Exception:
            pass  # Email sending is optional
        
        messages.success(request, f'Rejected membership for {member.get_full_name()}.')
    else:
        messages.warning(request, f'{member.get_full_name()} is not pending approval.')
    
    return redirect('members:pending_approvals')


@staff_member_required
def approve_all_pending(request):
    """Approve all pending members at once"""
    if request.method == 'POST':
        pending_members = Member.objects.filter(membership_status='pending', is_active=True)
        count = pending_members.count()
        
        if count > 0:
            # Update all to active
            pending_members.update(
                membership_status='active',
                membership_start_date=timezone.now().date()
            )
            
            # Send approval emails
            for member in pending_members:
                try:
                    send_mail(
                        subject='Membership Approved - Community Association',
                        message=f'Dear {member.get_full_name()},\n\n'
                                f'Your membership has been approved! You now have full access to all member features.\n\n'
                                f'Welcome to our community!\n\n'
                                f'Best regards,\n'
                                f'Community Association Team',
                        from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else 'noreply@example.com',
                        recipient_list=[member.email],
                        fail_silently=True,
                    )
                except Exception:
                    pass
            
            messages.success(request, f'Successfully approved {count} member(s)!')
        else:
            messages.info(request, 'No pending members to approve.')
    
    return redirect('members:pending_approvals')
