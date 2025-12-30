from django.urls import path,include
from .views import BlogModelView
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('blog',BlogModelView)

urlpatterns = router.urls