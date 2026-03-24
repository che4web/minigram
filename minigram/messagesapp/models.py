from django.db import models
from profileapp.models import Profile

# Create your models here.
#


class Chat(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(
        Profile, on_delete=models.PROTECT, related_name="chat_owner"
    )
    members = models.ManyToManyField(Profile)


class Message(models.Model):
    text = models.CharField(max_length=255)
    author = models.ForeignKey(Profile, on_delete=models.PROTECT, blank=True, null=True)
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
