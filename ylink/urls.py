from django.contrib import admin
from django.urls import path, include
from links.views import Test
from rest_framework.authtoken.views import obtain_auth_token 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('api.routers')),
    path('<str:short>', Test.as_view()),
    path('', include('users.routers')),
    path('login/', obtain_auth_token)
]
