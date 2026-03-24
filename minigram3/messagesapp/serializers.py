from messagesapp.models import Message, Chat
from profileapp.models import Profile
from tools.serializers import ModelSerializerId

from rest_framework import serializers


class ChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat
        fields = "__all__"


class ProfileInlineSerializer(ModelSerializerId):
    class Meta:
        model = Profile
        fields = "__all__"


class MessageSerializer(serializers.ModelSerializer):
    author = ProfileInlineSerializer(read_only=True)

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user.profile
        return super().create(validated_data)

    def update(self, instance, validated_data):
        validated_data.pop("text")
        return super().update(instance, validated_data)

    class Meta:
        model = Message
        fields = "__all__"
