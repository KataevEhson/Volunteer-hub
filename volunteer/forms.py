from django import forms

from .models import Application, Event, Fund, ItemDonation, MoneyDonation, User, VideoLesson


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'starts_at', 'capacity', 'category', 'skills', 'photo', 'address']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['event']


class MoneyDonationForm(forms.ModelForm):
    class Meta:
        model = MoneyDonation
        fields = ['amount']
        labels = {'amount': 'Сумма, сомони'}

    def clean_amount(self):
        amount = self.cleaned_data['amount']
        if amount <= 0:
            raise forms.ValidationError('Укажи сумму больше нуля.')
        return amount


class ItemDonationForm(forms.ModelForm):
    quantity = forms.IntegerField(label='Количество', min_value=1, initial=1)

    class Meta:
        model = ItemDonation
        fields = ['title', 'quantity']
        labels = {'title': 'Название вещи'}


class ProfileForm(forms.ModelForm):
    photo = forms.ImageField(required=False, widget=forms.FileInput)

    class Meta:
        model = User
        fields = ['username', 'photo']


class LessonForm(forms.ModelForm):
    class Meta:
        model = VideoLesson
        fields = ['title', 'video']
        labels = {'title': 'Название урока', 'video': 'Видео'}


class RegistrationForm(forms.Form):
    username = forms.CharField(max_length=150)
    email = forms.EmailField(max_length=254)
    phone = forms.CharField()
    password = forms.CharField(strip=False)
    photo = forms.ImageField()

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Этот логин уже занят.')
        return username
