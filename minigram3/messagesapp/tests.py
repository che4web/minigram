from django.test import TestCase, Client, AsyncClient
from messagesapp.models import Chat
from profileapp.models import Profile
from django.contrib.auth.models import User
import nats

from asgiref.sync import async_to_sync, sync_to_async
import asyncio
import json


# Create your tests here.
@async_to_sync
async def get_nats_sub(chat_id):
    nc = await nats.connect(["nats://localhost:4222"])
    sub = await nc.subscribe(f"messages.{chat_id}")
    return sub


@async_to_sync
async def get_nest_msg(sub):
    return await sub.next_msg()


class ProjectTestTest(TestCase):
    # fixtures=['test_db.json']
    def setUp(self):
        user = User(username="tes_user")
        user.save()
        self.user = user

        profile = Profile(name="test_profile", user=user)
        profile.save()
        self.profile = profile
        chat = Chat(name="test", owner=profile)
        chat.save()
        self.chat = chat
        pass

    def test_create_messages(self):
        client = Client()
        client.force_login(self.user)
        data = {"text": "hello", "chat": self.chat.id}
        response = client.post("/api/message/", data)
        data = response.json()
        self.assertEqual(response.status_code, 201)
        self.assertEqual(data["author"]["id"], self.profile.id)
        self.assertEqual(data["chat"], self.chat.id)

    async def test_user_case1(self):
        client = AsyncClient()
        await sync_to_async(client.force_login)(self.user)
        nc = await nats.connect()
        sub_client1 = await nc.subscribe(f"messages.{self.chat.id}")
        data = {"text": "hello", "chat": self.chat.id}
        response = await client.post("/api/message/", data)

        msg = await sub_client1.next_msg()
        msg_data = json.loads(msg.data)

        msg_data["is_read"] = True
        msg_data["text"] = "foo"

        sub_client2 = await nc.subscribe(f"messages.{self.chat.id}")

        response = await client.put(
            f"/api/message/{msg_data['id']}/", msg_data, content_type="application/json"
        )

        msg = await sub_client2.next_msg()
        data2 = json.loads(msg.data)

        self.assertEqual(data2["is_read"], True)
        self.assertEqual(data2["text"], "hello")
