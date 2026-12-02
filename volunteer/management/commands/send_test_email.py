from os import getenv

from django.core.management.base import BaseCommand, CommandError

from volunteer.views import send_test_email


class Command(BaseCommand):
    help = 'Отправляет тестовое письмо на Gmail из .env'

    def handle(self, *args, **options):
        email = getenv('EMAIL_HOST_USER')
        if not email or not getenv('EMAIL_HOST_PASSWORD'):
            raise CommandError('Заполни EMAIL_HOST_USER и EMAIL_HOST_PASSWORD в .env')

        if '@' not in email:
            email += '@gmail.com'

        try:
            sent = send_test_email(email)
        except OSError as error:
            raise CommandError(f'Ошибка отправки SMTP ({type(error).__name__})') from None

        if sent != 1:
            raise CommandError('Тестовое письмо не отправлено')

        self.stdout.write(self.style.SUCCESS('Тестовое письмо отправлено'))
