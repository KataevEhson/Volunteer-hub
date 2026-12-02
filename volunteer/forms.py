from django import forms

from .models import Application, Event, Fund, ItemDonation, MoneyDonation, User


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'starts_at', 'capacity', 'category', 'skills']


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['event']


class RegisterForm(forms.ModelForm):
    email = forms.EmailField(label='Почта')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'photo', 'password']
        labels = {'username': 'Логин', 'phone': 'Телефон', 'photo': 'Фото'}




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
    class Meta:
        model = ItemDonation
        fields = ['title', 'quantity']
        labels = {'title': 'Название вещи', 'quantity': 'Количество'}

    def clean_quantity(self):
        quantity = self.cleaned_data['quantity']
        if quantity == 0:
            raise forms.ValidationError('Укажи хотя бы одну вещь.')
        return quantity


class FundForm(forms.ModelForm):
    class Meta:
        model = Fund
        fields = ['name']
        labels = {'name': 'Название фонда'}
