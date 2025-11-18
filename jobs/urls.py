from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, JobViewSet, ApplyView, MyApplicationsView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = DefaultRouter()
router.register('jobs', JobViewSet)

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('apply/', ApplyView.as_view()),
    path('myapplications/', MyApplicationsView.as_view()),
    path('', include(router.urls)),
]
