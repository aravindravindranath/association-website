from django.urls import path
from . import views

app_name = 'members'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('directory/', views.member_directory, name='directory'),
    
    # Admin approval URLs
    path('pending-approvals/', views.pending_approvals, name='pending_approvals'),
    path('approve/<int:member_id>/', views.approve_member, name='approve_member'),
    path('reject/<int:member_id>/', views.reject_member, name='reject_member'),
    path('approve-all/', views.approve_all_pending, name='approve_all_pending'),
]
