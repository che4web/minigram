from django.db import models
import nats
from profileapp.models import Profile

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
import json

# Create your models here.
#


class Chat(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(Profile, on_delete=models.PROTECT)
    members = models.ManyToManyField(Profile, related_name="chat_memeber")


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    author = models.ForeignKey(Profile, on_delete=models.PROTECT, null=True, blank=True)
    is_read = models.BooleanField(default=False, blank=True)


@receiver(post_save, sender=Message)
async def update_messages(sender, instance, created, raw, **kwargs):
    nc = await nats.connect(["nats://localhost:4222"])
    data = json.dumps(
        {
            "id": instance.id,
            "text": instance.text,
            "chat": instance.chat.id,
            "is_read": instance.is_read,
            # "author": {
            #    "id": instance.author.id,
            #    "name": instance.author.name,
            # },
        }
    )
    await nc.publish(f"messages.{instance.chat.id}", data.encode())
    await nc.drain()
