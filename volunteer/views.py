from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.core.mail import send_mail
from django.db import IntegrityError
from django.shortcuts import render, redirect
from .forms import *
from .models import *


def skills(request):
    skills = Skill.objects.all()
    return render(request, 'crud/skill_list.html', {'skills': skills})


def events(request):
    events = Event.objects.select_related('category')
    return render(request, 'crud/event_list.html', {'events': events})


def event(request, pk):
    events = Event.objects.filter(id=pk)
    if not events:
        return redirect('events')

    event = events.get()
    applications = Application.objects.filter(event=event, status=True)

    return render(request, 'crud/event_detail.html', {'event': event, 'applications': applications})


@login_required
@permission_required('volunteer.add_event', raise_exception=True)
def add_event(request):
    form = EventForm()
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)

    if form.is_valid():
        event = form.save(commit=False)
        event.organizer = request.user
        event.save()
        return redirect('events')

    return render(request, 'crud/event_form.html', {'form': form})


@login_required
def edit_event(request, pk):
    events = Event.objects.filter(id=pk, organizer=request.user)
    if not events:
        return redirect('events')

    event = events.get()
    form = EventForm(instance=event)
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)

    if form.is_valid():
        form.save()
        return redirect('events')

    return render(request, 'crud/event_form.html', {'form': form})





@login_required
def delete_event(request, pk):
    events = Event.objects.filter(id=pk, organizer=request.user)
    if request.method == 'POST':
        events.delete()
        return redirect('events')

    for event in events:
        return render(request, 'crud/event_delete.html', {'item': event})

    return redirect('events')

def admin_group(user):
    return user.groups.filter(name='Admins')


def applications(request):
    applications = Application.objects.select_related('volunteer', 'event__category')
    return render(request, 'crud/application_list.html', {'applications': applications})


@login_required
@user_passes_test(admin_group, login_url='applications', redirect_field_name=None)
def accept_application(request, pk):
    if request.method != 'POST':
        return redirect('applications')

    applications = Application.objects.filter(id=pk, status=False)
    if applications:

        application = applications.get()
        application.status = True
        application.save()

        

    return redirect('applications')






@login_required
def add_application(request):
    form = ApplicationForm()
    if request.method == 'POST':
        form = ApplicationForm(request.POST)

    if form.is_valid():
        application = form.save(commit=False)
        application.volunteer = request.user
        application.status = False
        application.save()
        return redirect('applications')

    return render(request, 'crud/application_form.html', {'form': form})







@login_required
def edit_application(request, pk):
    applications = Application.objects.filter(id=pk, volunteer=request.user, status=False)
    if not applications:
        return redirect('applications')

    application = applications.get()
    form = ApplicationForm(instance=application)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)

    if form.is_valid():
        form.save()
        return redirect('applications')

    return render(request, 'crud/application_form.html', {'form': form})


@login_required
def delete_application(request, pk):
    applications = Application.objects.filter(id=pk, volunteer=request.user)
    if request.method == 'POST':
        applications.delete()
        return redirect('applications')


    if not applications:
        return redirect('applications')

    application = applications.get()

    return render(request, 'crud/application_delete.html', {'item': application})

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        if not form.is_valid():
            errors = [error for field in form.errors.values() for error in field]
            return render(request, 'registration.html', {'errors': errors})

        try:
            user = User.objects.create_user(**form.cleaned_data)
        except IntegrityError:
            return render(request, 'registration.html', {'errors': ['Этот логин уже занят.']})

        group, created = Group.objects.get_or_create(name='Users')
        user.groups.add(group)
        login(request, user)
        return redirect('profile')

    return render(request, 'registration.html')


def signin(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = AuthenticationForm(request)
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

    if form.is_valid():
        login(request, form.get_user())
        return redirect('home')

    return render(request, 'login.html', {'form': form})


@login_required
def signout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('profile')


@login_required
def profile(request):
    return render(request, 'profile.html')


@login_required
def edit_profile(request):
    form = ProfileForm(instance=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)

    if form.is_valid():
        form.save()
        return redirect('profile')

    return render(request, 'edit_profile.html', {'form': form})


def send_test_email(email):
    subject = 'Проверка почты'
    message = 'Привет! Это тестовое письмо.'
    recipients = [email]

    return send_mail(subject, message, None, recipients)


@login_required
def change_password(request):
    form = PasswordChangeForm(request.user)
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)

    if form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        return redirect('profile')

    return render(request, 'change_password.html', {'form': form})


def funds(request):
    funds = Fund.objects.all()

    return render(request, 'fund_list.html', {'funds': funds})


@login_required
def donate_money(request, pk):
    funds = Fund.objects.filter(id=pk)
    if not funds:
        return redirect('funds')
    fund = funds.get()
    form = MoneyDonationForm()
    if request.method == 'POST':
        form = MoneyDonationForm(request.POST)

    if form.is_valid():
        donation = form.save(commit=False)
        donation.user = request.user
        donation.fund = fund
        donation.save()
        return redirect('donate_money', pk=fund.pk)

    donations = MoneyDonation.objects.filter(user=request.user)
    return render(request, 'donate_money.html', {'form': form, 'donations': donations, 'fund': fund})


@login_required
def donate_items(request, pk):
    funds = Fund.objects.filter(id=pk)
    if not funds:
        return redirect('funds')
    fund = funds.get()
    form = ItemDonationForm()
    if request.method == 'POST':
        form = ItemDonationForm(request.POST)

    if form.is_valid():
        donation = form.save(commit=False)
        donation.user = request.user
        donation.fund = fund
        donation.save()
        return redirect('donate_items', pk=fund.pk)

    donations = ItemDonation.objects.filter(user=request.user)
    return render(request, 'donate_items.html', {'form': form, 'donations': donations, 'fund': fund})






def find_events(request):
    name = request.GET.get('q')
    if not name:
        return redirect('events')

    events = Event.objects.filter(title__icontains=name)
    return render(request, 'crud/event_list.html', {'events': events})


def find_skills(request):
    name = request.GET.get('q')
    if not name:
        return redirect('skills')

    skills = Skill.objects.filter(title__icontains=name)
    return render(request, 'crud/skill_list.html', {'skills': skills})


def find_applications(request):
    name = request.GET.get('q')
    if not name:
        return redirect('applications')

    applications = Application.objects.filter(volunteer__username__icontains=name)
    return render(request, 'crud/application_list.html', {'applications': applications})


def find_participants(request, pk):
    events = Event.objects.filter(id=pk)
    if not events:
        return redirect('events')

    event = events.get()
    name = request.GET.get('q')
    if not name:
        return redirect('event', pk=pk)

    applications = Application.objects.filter(event=event, status=True, volunteer__username__icontains=name)
    return render(request, 'crud/event_detail.html', {'event': event, 'applications': applications})



def find_funds(request):
    name = request.GET.get('q')
    if not name:
        return redirect('funds')

    funds = Fund.objects.filter(name__icontains=name)
    return render(request, 'fund_list.html', {'funds': funds})


@login_required
def find_money(request, pk):
    funds = Fund.objects.filter(id=pk)
    if funds:
        fund = funds.get()
        name = request.GET.get('q')
        if not name:
            return redirect('donate_money', pk=fund.pk)

        donations = MoneyDonation.objects.filter(user=request.user, fund__name__icontains=name)
        form = MoneyDonationForm()
        return render(request, 'donate_money.html', {'fund': fund, 'form': form, 'donations': donations})

    return redirect('funds')


@login_required
def find_items(request, pk):
    funds = Fund.objects.filter(id=pk)
    if funds:
        fund = funds.get()
        name = request.GET.get('q')
        if not name:
            return redirect('donate_items', pk=fund.pk)

        donations = ItemDonation.objects.filter(user=request.user, title__icontains=name)
        form = ItemDonationForm()
        return render(request, 'donate_items.html', {'fund': fund, 'form': form, 'donations': donations})

    return redirect('funds')


def find_categories(request):
    selected_categories = request.GET
    if not selected_categories:
        return redirect('events')

    events = Event.objects.filter(category__name__in=selected_categories)
    return render(request, 'crud/event_list.html', {'events': events})


def lessons(request):
    videos = VideoLesson.objects.all()
    return render(request, 'lessons.html', {'videos': videos})


@login_required
def add_lesson(request):
    form = LessonForm()
    if request.method == 'POST':
        form = LessonForm(request.POST, request.FILES)

    if form.is_valid():
        lesson = form.save(commit=False)
        lesson.author = request.user
        lesson.save()
        return redirect('lessons')

    return render(request, 'lesson_form.html', {'form': form})


@login_required
def delete_lesson(request, pk):
    videos = VideoLesson.objects.filter(id=pk, author=request.user)
    if request.method == 'POST':
        if videos:
            lesson = videos.get()
            video = lesson.video
            lesson.delete()
            video.delete(save=False)

    return redirect('lessons')
