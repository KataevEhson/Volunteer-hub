from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

class User(AbstractUser):
    phone = models.CharField()
    photo = models.ImageField(upload_to='profiles/')




class Category(models.Model):
    name = models.CharField(max_length=50)



class Skill(models.Model):
    title = models.TextField()


class Event(models.Model):
   title = models.CharField(max_length=120)
   photo = models.ImageField(upload_to='events/', blank=True)
   address = models.CharField(max_length=200)
   starts_at = models.CharField() 
   capacity = models.IntegerField()
   category = models.ForeignKey(Category, on_delete=models.CASCADE)
   organizer = models.ForeignKey(User, on_delete=models.CASCADE)
   skills = models.ManyToManyField(Skill)

   def __str__(self):
       return self.title 



class Application(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    volunteer = models.ForeignKey(User , on_delete=models.CASCADE)
    status = models.BooleanField()
    created_at = models.DateField(default=timezone.localdate)
    class Meta:
        permissions = [
            ('accept_application', 'Approve volunteer application'),
            ('reject_application', 'Reject volunteer application'),
        ]


class ConfirmEmail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    attempts = models.PositiveSmallIntegerField(default=0)





class Fund(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name




class MoneyDonation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    fund = models.ForeignKey(Fund, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)


class ItemDonation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    fund = models.ForeignKey(Fund, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(default=1)


class VideoLesson(models.Model):
    title = models.CharField(max_length=120)
    video = models.FileField(upload_to='lessons/')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
