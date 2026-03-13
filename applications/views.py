from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count, Q
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

from .models import JobPosting, UserApplication, Feedback
from .forms import (
    CustomUserCreationForm, JobPostingForm, UserApplicationForm,
    FeedbackForm, InterviewScheduleForm, StatusUpdateForm
)


# ───────────────────────────────────────────────
#  AUTH
# ───────────────────────────────────────────────

def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to InternTrack, {user.username}!')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


# ───────────────────────────────────────────────
#  SHARED DASHBOARD ROUTER
# ───────────────────────────────────────────────

@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    return redirect('user_dashboard')


# ───────────────────────────────────────────────
#  USER VIEWS
# ───────────────────────────────────────────────

@login_required
def user_dashboard(request):
    apps = UserApplication.objects.filter(user=request.user)
    stats = {
        'total': apps.count(),
        'applied': apps.filter(status='Applied').count(),
        'interview': apps.filter(status='Interview Scheduled').count(),
        'offer': apps.filter(status='Offer').count(),
        'rejected': apps.filter(status='Rejected').count(),
    }
    upcoming_interviews = apps.filter(
        status='Interview Scheduled',
        interview_date__gte=timezone.now()
    ).order_by('interview_date')[:5]
    recent_apps = apps.order_by('-created_at')[:5]
    return render(request, 'applications/user/dashboard.html', {
        'stats': stats,
        'upcoming_interviews': upcoming_interviews,
        'recent_apps': recent_apps,
    })


@login_required
def job_list(request):
    query = request.GET.get('q', '')
    type_filter = request.GET.get('type', '')
    jobs = JobPosting.objects.filter(is_active=True)
    if query:
        jobs = jobs.filter(Q(title__icontains=query) | Q(company__icontains=query) | Q(location__icontains=query))
    if type_filter:
        jobs = jobs.filter(type=type_filter)
    # Mark which jobs the user has already applied to
    applied_job_ids = set(UserApplication.objects.filter(user=request.user).values_list('job_id', flat=True))
    return render(request, 'applications/user/job_list.html', {
        'jobs': jobs,
        'applied_job_ids': applied_job_ids,
        'query': query,
        'type_filter': type_filter,
    })


@login_required
def job_apply(request, pk):
    job = get_object_or_404(JobPosting, pk=pk, is_active=True)
    # Check if already applied
    if UserApplication.objects.filter(user=request.user, job=job).exists():
        messages.warning(request, 'You have already applied to this position.')
        return redirect('job_list')
    if request.method == 'POST':
        form = UserApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.user = request.user
            app.job = job
            app.save()
            messages.success(request, f'Successfully applied to {job.title} at {job.company}!')
            return redirect('my_applications')
    else:
        form = UserApplicationForm()
    return render(request, 'applications/user/apply.html', {'form': form, 'job': job})


@login_required
def my_applications(request):
    apps = UserApplication.objects.filter(user=request.user).select_related('job')
    return render(request, 'applications/user/my_applications.html', {'applications': apps})


@login_required
def feedback_create(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.user = request.user
            fb.save()
            messages.success(request, 'Thank you for your feedback!')
            return redirect('user_dashboard')
    else:
        form = FeedbackForm()
    return render(request, 'applications/user/feedback.html', {'form': form})


# ───────────────────────────────────────────────
#  ADMIN VIEWS
# ───────────────────────────────────────────────

@staff_member_required
def admin_dashboard(request):
    total_users = User.objects.filter(is_staff=False).count()
    total_jobs = JobPosting.objects.count()
    total_apps = UserApplication.objects.count()
    stats = {
        'total_users': total_users,
        'total_jobs': total_jobs,
        'total_apps': total_apps,
        'applied': UserApplication.objects.filter(status='Applied').count(),
        'interview': UserApplication.objects.filter(status='Interview Scheduled').count(),
        'offer': UserApplication.objects.filter(status='Offer').count(),
        'rejected': UserApplication.objects.filter(status='Rejected').count(),
    }
    recent_apps = UserApplication.objects.select_related('user', 'job').order_by('-created_at')[:10]
    recent_feedback = Feedback.objects.select_related('user').order_by('-created_at')[:5]
    return render(request, 'applications/admin/dashboard.html', {
        'stats': stats,
        'recent_apps': recent_apps,
        'recent_feedback': recent_feedback,
    })


@staff_member_required
def admin_job_list(request):
    jobs = JobPosting.objects.annotate(applicant_count=Count('applications')).order_by('-created_at')
    return render(request, 'applications/admin/job_list.html', {'jobs': jobs})


@staff_member_required
def admin_job_create(request):
    if request.method == 'POST':
        form = JobPostingForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()
            messages.success(request, f'Job posting "{job.title}" created successfully.')
            return redirect('admin_job_list')
    else:
        form = JobPostingForm()
    return render(request, 'applications/admin/job_form.html', {'form': form, 'title': 'Post New Job / Internship'})


@staff_member_required
def admin_job_edit(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)
    if request.method == 'POST':
        form = JobPostingForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job posting updated.')
            return redirect('admin_job_list')
    else:
        form = JobPostingForm(instance=job)
    return render(request, 'applications/admin/job_form.html', {'form': form, 'title': 'Edit Job Posting', 'job': job})


@staff_member_required
def admin_job_delete(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job posting deleted.')
        return redirect('admin_job_list')
    return render(request, 'applications/admin/job_confirm_delete.html', {'job': job})


@staff_member_required
def admin_applicants(request, pk):
    job = get_object_or_404(JobPosting, pk=pk)
    applications = UserApplication.objects.filter(job=job).select_related('user').order_by('-created_at')
    return render(request, 'applications/admin/applicants.html', {'job': job, 'applications': applications})


@staff_member_required
def admin_schedule_interview(request, pk):
    application = get_object_or_404(UserApplication, pk=pk)
    if request.method == 'POST':
        form = InterviewScheduleForm(request.POST, instance=application)
        if form.is_valid():
            app = form.save(commit=False)
            if app.interview_date:
                app.status = 'Interview Scheduled'
                app.save()
                # Send email reminder
                if application.user.email:
                    try:
                        send_mail(
                            subject=f'Interview Scheduled — {application.job.title} at {application.job.company}',
                            message=(
                                f'Hi {application.user.first_name or application.user.username},\n\n'
                                f'Your interview for the position "{application.job.title}" at {application.job.company} '
                                f'has been scheduled for {app.interview_date.strftime("%d %B %Y, %I:%M %p")}.\n\n'
                                f'Notes: {app.notes or "No additional notes."}\n\n'
                                f'Best of luck!\n— InternTrack Team'
                            ),
                            from_email=settings.DEFAULT_FROM_EMAIL,
                            recipient_list=[application.user.email],
                            fail_silently=True,
                        )
                        messages.success(request, 'Interview scheduled and email reminder sent!')
                    except Exception:
                        messages.success(request, 'Interview scheduled. (Email could not be sent.)')
                else:
                    messages.success(request, 'Interview scheduled. (No email on file for this user.)')
            else:
                app.save()
                messages.success(request, 'Application status updated.')
            return redirect('admin_applicants', pk=application.job.pk)
    else:
        form = InterviewScheduleForm(instance=application)
    return render(request, 'applications/admin/schedule_interview.html', {
        'form': form,
        'application': application,
    })


@staff_member_required
def admin_update_status(request, pk):
    application = get_object_or_404(UserApplication, pk=pk)
    if request.method == 'POST':
        form = StatusUpdateForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, f'Status updated to "{application.status}".')
            return redirect('admin_applicants', pk=application.job.pk)
    else:
        form = StatusUpdateForm(instance=application)
    return render(request, 'applications/admin/update_status.html', {
        'form': form,
        'application': application,
    })


@staff_member_required
def admin_user_list(request):
    users = User.objects.filter(is_staff=False).annotate(app_count=Count('applications')).order_by('-date_joined')
    return render(request, 'applications/admin/user_list.html', {'users': users})


@staff_member_required
def admin_user_delete(request, pk):
    user = get_object_or_404(User, pk=pk, is_staff=False)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted.')
        return redirect('admin_user_list')
    return render(request, 'applications/admin/user_confirm_delete.html', {'target_user': user})


@staff_member_required
def admin_feedback_list(request):
    feedbacks = Feedback.objects.select_related('user').order_by('-created_at')
    return render(request, 'applications/admin/feedback_list.html', {'feedbacks': feedbacks})
