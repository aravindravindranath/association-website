from django.urls import path
from . import views

app_name = 'welfare'

urlpatterns = [
    path('', views.program_list, name='programs'),
    path('<int:program_id>/apply/', views.apply_for_program, name='apply'),
    path('my-requests/', views.my_requests, name='my_requests'),
]
