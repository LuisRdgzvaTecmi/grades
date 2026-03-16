from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Subject, GradableActivity
from .forms import SubjectForm, GradableActivityForm


# ── Subject views ────────────────────────────────────────────────

def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'grades/subject_list.html', {'subjects': subjects})


def subject_create(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject created successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm()
    return render(request, 'grades/subject_form.html', {
        'form': form,
        'title': 'New Subject',
    })


def subject_update(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject updated successfully.')
            return redirect('subject_list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'grades/subject_form.html', {
        'form': form,
        'title': f'Edit Subject — {subject.name}',
    })


def subject_delete(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        messages.success(request, 'Subject deleted successfully.')
        return redirect('subject_list')
    return render(request, 'grades/subject_confirm_delete.html', {
        'subject': subject,
    })


def subject_detail(request, pk):
    subject = get_object_or_404(Subject, pk=pk)
    activities = subject.activities.all()

    # Compute simple stats
    total = activities.count()
    if total:
        from django.db.models import Avg, Max, Min
        stats = activities.aggregate(avg=Avg('grade'), best=Max('grade'), worst=Min('grade'))
    else:
        stats = {'avg': None, 'best': None, 'worst': None}

    return render(request, 'grades/subject_detail.html', {
        'subject': subject,
        'activities': activities,
        'stats': stats,
        'total': total,
    })


# ── Activity views ───────────────────────────────────────────────

def activity_create(request, subject_pk):
    subject = get_object_or_404(Subject, pk=subject_pk)
    if request.method == 'POST':
        form = GradableActivityForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.subject = subject
            activity.save()
            messages.success(request, 'Activity added successfully.')
            return redirect('subject_detail', pk=subject.pk)
    else:
        form = GradableActivityForm()
    return render(request, 'grades/activity_form.html', {
        'form': form,
        'subject': subject,
        'title': f'New Activity — {subject.name}',
    })


def activity_update(request, pk):
    activity = get_object_or_404(GradableActivity, pk=pk)
    if request.method == 'POST':
        form = GradableActivityForm(request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, 'Activity updated successfully.')
            return redirect('subject_detail', pk=activity.subject.pk)
    else:
        form = GradableActivityForm(instance=activity)
    return render(request, 'grades/activity_form.html', {
        'form': form,
        'subject': activity.subject,
        'title': f'Edit Activity — {activity.get_activity_type_display()}',
    })


def activity_delete(request, pk):
    activity = get_object_or_404(GradableActivity, pk=pk)
    subject_pk = activity.subject.pk
    if request.method == 'POST':
        activity.delete()
        messages.success(request, 'Activity deleted successfully.')
        return redirect('subject_detail', pk=subject_pk)
    return render(request, 'grades/activity_confirm_delete.html', {
        'activity': activity,
    })
