from django.contrib import admin
from .models import JobPosting, UserApplication, Feedback


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'type', 'is_active', 'created_at')
    list_filter = ('type', 'is_active')
    search_fields = ('title', 'company')


@admin.register(UserApplication)
class UserApplicationAdmin(admin.ModelAdmin):
    list_display = ('user', 'job', 'status', 'applied_date', 'interview_date')
    list_filter = ('status',)
    search_fields = ('user__username', 'job__title')


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'rating', 'created_at')
    list_filter = ('rating',)
