from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.core.mail import send_mail
from django.db.models import Sum
from django.shortcuts import render, redirect
from .forms import *
from .models import *


def skill_list(request):
    skills = Skill.objects.all()
    return render(request, 'crud/skill_list.html', {'skills': skills})


def event_list(request):
    events = Event.objects.select_related('category')
    return render(request, 'crud/event_list.html', {'events': events})


def event_detail(request, pk):
    events = Event.objects.filter(id=pk)
    if not events:
        return redirect('event_list')

    event = events.get()
    applications = Application.objects.filter(event=event, status=True).select_related('volunteer')

    return render(request, 'crud/event_detail.html', {'event': event,'applications': applications,})


@login_required
@permission_required('volunteer.add_event', raise_exception=True)
def event_create(request):
    form = EventForm()
    if request.method == 'POST':
        form = EventForm(request.POST)

    if form.is_valid():
        event = form.save(commit=False)
        event.organizer = request.user
        event.save()
        form.save_m2m()
        return redirect('event_list')

    return render(request, 'crud/event_form.html', {'form': form})





@login_required
def event_update(request, pk):
    for event in Event.objects.filter(id=pk, organizer=request.user):
        form = EventForm(instance=event)
        if request.method == 'POST':
            form = EventForm(request.POST, instance=event)

        if form.is_valid():
            form.save()
            return redirect('event_list')

        return render(request, 'crud/event_form.html', {'form': form})

    return redirect('event_list')

@login_required
def event_delete(request, pk):
    events = Event.objects.filter(id=pk, organizer=request.user)
    if request.method == 'POST':
        events.delete()
        return redirect('event_list')

    for event in events:
        return render(request, 'crud/event_delete.html', {'item': event})

    return redirect('event_list')

def admin_group(user):
    return bool(user.groups.filter(name='Admins'))


def application_list(request):
    applications = Application.objects.select_related('volunteer', 'event__category')
    admin_user = admin_group(request.user)
    return render(request, 'crud/application_list.html', {'applications': applications,'admin_user': admin_user,})


@login_required
@user_passes_test(admin_group, login_url='application_list', redirect_field_name=None)
def application_accept(request, pk):
    if request.method != 'POST':
        return redirect('application_list')

    applications = Application.objects.filter(id=pk, status=False)
    if applications:
        application = applications.get()
        application.status = True
        application.save(update_fields=['status'])

    return redirect('application_list')





@login_required
def application_create(request):
    form = ApplicationForm()
    if request.method == 'POST':
        form = ApplicationForm(request.POST)

    if form.is_valid():
        application = form.save(commit=False)
        application.volunteer = request.user
        application.status = False
        application.save()
        return redirect('application_list')

    return render(request, 'crud/application_form.html', {'form': form})


@login_required
def application_update(request, pk):
    for application in Application.objects.filter(id=pk, volunteer=request.user, status=False):
        form = ApplicationForm(instance=application)
        if request.method == 'POST':
            form = ApplicationForm(request.POST, instance=application)

        if form.is_valid():
            form.save()
            return redirect('application_list')

        return render(request, 'crud/application_form.html', {'form': form})

    return redirect('application_list')

@login_required
def application_delete(request, pk):
    applications = Application.objects.filter(id=pk, volunteer=request.user)
    if request.method == 'POST':
        applications.delete()
        return redirect('application_list')

    if not applications:
        return redirect('application_list')

    application = applications.get()

    return render(request, 'crud/application_delete.html', {'item': application})

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)

    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        group, created = Group.objects.get_or_create(name='Users')
        user.groups.add(group)
        login(request, user)
        return redirect('profile')

    return render(request, 'registration.html', {'form': form})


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


def send_test_email(email):
    subject = 'Проверка почты'
    message = 'Привет! Это тестовое письмо.'
    recipients = [email]

    return send_mail(subject, message, None, recipients)





@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect('profile')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'change_password.html', {'form' : form})


def fund_list(request):
    funds = Fund.objects.annotate(total=Sum('moneydonation__amount', default=0))
    admin_user = admin_group(request.user)

    return render(request, 'fund_list.html', {'funds': funds, 'admin_user': admin_user})


@login_required
@user_passes_test(admin_group, login_url='fund_list', redirect_field_name=None)
def fund_create(request):
    form = FundForm()
    if request.method == 'POST':
        form = FundForm(request.POST)

    if form.is_valid():
        form.save()
        return redirect('fund_list')

    return render(request, 'fund_form.html', {'form': form})


@login_required
def donate_money(request, pk):
    funds = Fund.objects.filter(id=pk)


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



# сделай мне везде поиск где возможно и поиск по имени самое главное сделай код максимално легким без сложных функции 




