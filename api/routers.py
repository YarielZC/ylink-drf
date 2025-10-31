from rest_framework.routers import DefaultRouter
from links.views import LinkViewSet

router = DefaultRouter()

router.register('links', LinkViewSet, 'links')

urlpatterns = router.urls