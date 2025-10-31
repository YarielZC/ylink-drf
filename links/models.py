from django.db import models
from django.contrib.auth.models import User

class Link(models.Model):
    label = models.CharField(max_length=50, default=None, null=True, blank=True)
    description = models.TextField(max_length=200, default=None, null=True, blank=True)
    redirect_url = models.CharField()
    short_url = models.CharField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    count_touch = models.IntegerField(default=0)
    max_touch_count = models.IntegerField(default=0)
    
    def __str__(self) -> str:
        return self.owner.username + ' - ' + self.redirect_url