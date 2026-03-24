from messagesapp.models import Message, Chat
from profileapp.models import Profile
from tools.serializers import ModelSerializerId

# from profileapp.models import Profile
from rest_framework import serializers


class ChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat
        fields = "__all__"


class ProfileInlinSerializer(ModelSerializerId):
    class Meta:
        model = Profile
        fields = "__all__"


class MessageSerializer(serializers.ModelSerializer):
    author = ProfileInlinSerializer(required=False, allow_null=True)

    def create(self, validated_data):
        validated_data["author"] = self.context["request"].user.profile
        return super().create(validated_data)

    class Meta:
        model = Message
        fields = "__all__"
