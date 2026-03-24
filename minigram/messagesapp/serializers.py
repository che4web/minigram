from messagesapp.models import Message, Chat
from profileapp.models import Profile
from rest_framework import serializers


class ProfileInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"


class MessageSerializer(serializers.ModelSerializer):
    author = ProfileInlineSerializer(required=False, allow_null=True)

    class Meta:
        model = Message
        fields = "__all__"


class ChatSerializer(serializers.ModelSerializer):
    owner = ProfileInlineSerializer()

    class Meta:
        model = Chat
        fields = "__all__"
