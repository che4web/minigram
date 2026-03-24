from rest_framework import viewsets, status
from rest_framework.response import Response
from messagesapp.models import Message, Chat
from profileapp.models import Profile
from profileapp.serializers import ProfileSerializer
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import FilterSet
from rest_framework.filters import OrderingFilter
from rest_framework.decorators import action


class ProfileSetFilter(FilterSet):
    class Meta:
        model = Profile
        fields = "__all__"


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.filter()
    model = Profile
    serializer_class = ProfileSerializer
    filter_backends = (DjangoFilterBackend, OrderingFilter)
    filterset_class = ProfileSetFilter
