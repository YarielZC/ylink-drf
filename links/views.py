from typing import Any
from django.http import HttpRequest
from django.http.response import HttpResponse as HttpResponse
from rest_framework import viewsets, views
from django.shortcuts import get_object_or_404
from django.views.generic.base import RedirectView
from links.models import Link
from links.serializers import LinkSerializer
from links.logic import create_random_url
from links.permissions import IsOwnerOrAdmin
from django.db.models import F
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
import json

# Viewset but it is not allowed updated the redirect field
class LinkViewSet(viewsets.ModelViewSet):
    queryset = Link.objects.all()
    serializer_class = LinkSerializer
    permission_classes = [IsOwnerOrAdmin]
    authentication_classes = [TokenAuthentication, SessionAuthentication]

    def get_queryset(self):
        user = self.request.user

        return Link.objects.filter(owner=user.pk)

    def get_serializer(self, *args, **kwargs):
        serializer = super().get_serializer(*args, **kwargs)

        if self.action in ('update', 'partial_update'):
            serializer.fields['redirect_url'].read_only = True

        return serializer
    

    def perform_create(self, serializer):
        user = self.request.user
        short_link = create_random_url(5)
        serializer.save(owner=user, short_url=short_link)

# Redirect view
class Test(RedirectView):
    permanent = True

    def get_redirect_url(self, *args: Any, **kwargs: Any) -> str | None:
        short_url = kwargs.get('short')
        link = get_object_or_404(Link, short_url=short_url)        
        Link.objects.filter(pk=link.pk).update(count_touch=F('count_touch') + 1)
        
        if link.max_touch_count > 0:
            if link.count_touch + 1 >= link.max_touch_count:
                link.delete()


        return link.redirect_url
