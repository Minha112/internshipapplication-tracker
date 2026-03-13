from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('signup/', views.signup, name='signup'),

    # Shared router
    path('', views.dashboard, name='dashboard'),

    # User portal
    path('my-dashboard/', views.user_dashboard, name='user_dashboard'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:pk>/apply/', views.job_apply, name='job_apply'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('feedback/', views.feedback_create, name='feedback_create'),

    # Admin portal
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage/jobs/', views.admin_job_list, name='admin_job_list'),
    path('manage/jobs/create/', views.admin_job_create, name='admin_job_create'),
    path('manage/jobs/<int:pk>/edit/', views.admin_job_edit, name='admin_job_edit'),
    path('manage/jobs/<int:pk>/delete/', views.admin_job_delete, name='admin_job_delete'),
    path('manage/jobs/<int:pk>/applicants/', views.admin_applicants, name='admin_applicants'),
    path('manage/applications/<int:pk>/schedule-interview/', views.admin_schedule_interview, name='admin_schedule_interview'),
    path('manage/applications/<int:pk>/update-status/', views.admin_update_status, name='admin_update_status'),
    path('manage/users/', views.admin_user_list, name='admin_user_list'),
    path('manage/users/<int:pk>/delete/', views.admin_user_delete, name='admin_user_delete'),
    path('manage/feedback/', views.admin_feedback_list, name='admin_feedback_list'),
]