from django.shortcuts import render

from rest_framework import viewsets, status
from rest_framework.response import Response
from messagesapp.models import Message, Chat
from profileapp.models import Profile
from messagesapp.serializers import MessageSerializer, ChatSerializer
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import FilterSet
from rest_framework.filters import OrderingFilter
from rest_framework.decorators import action


class MessageSetFilter(FilterSet):
    class Meta:
        model = Message
        fields = "__all__"


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.filter()
    model = Message
    serializer_class = MessageSerializer
    filter_backends = (DjangoFilterBackend, OrderingFilter)
    filterset_class = MessageSetFilter


class ChatSetFilter(FilterSet):
    class Meta:
        model = Chat
        fields = "__all__"


class ChatViewSet(viewsets.ModelViewSet):
    queryset = Chat.objects.filter()
    model = Chat
    serializer_class = ChatSerializer
    filter_backends = (DjangoFilterBackend, OrderingFilter)
    filterset_class = ChatSetFilter
