from django.db import models
from profileapp.models import Profile


# Create your models here.
#
class Chat(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(Profile, on_delete=models.PROTECT)
    members = models.ManyToManyField(Profile, related_name="chat_member")


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(Profile, on_delete=models.PROTECT, blank=True, null=True)
    text = models.CharField(max_length=255)
