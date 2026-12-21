from django.contrib.auth import get_user_model
from django.db import models
import random

from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.
User=get_user_model()

def generet_code():
    while True:
        code= str(random.randint(1000,9999))
        if not Profile.objects.filter(user=code).exists():
            return code





class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    code = models.CharField(max_length=10, default=generet_code,unique=True)
    summa=models.PositiveIntegerField(default=0)
    def __str__(self):
        return self.user.username




@receiver(post_save,sender=User)
def create_profile(sender,instance,created, **kwargs):
    if created:
        Profile.objects.create(user=instance)










