from rest_framework import viewsets, status, response
from profileapp.models import Profile
from profileapp.serializers import ProfileSerializer
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import FilterSet
from rest_framework.filters import OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response


# Create your views here.
#
#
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

    @action(detail=False, methods=["GET"])
    def whoiam(self, request):
        user = self.request.user
        profile = ProfileSerializer(user.profile)
        return Response(profile.data)
