from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet, UserProfileViewSet, ActivityViewSet,
    TeamViewSet, TeamMemberViewSet, LeaderboardViewSet,
    ChallengeViewSet
)

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'profiles', UserProfileViewSet)
router.register(r'activities', ActivityViewSet, basename='activity')
router.register(r'teams', TeamViewSet)
router.register(r'team-members', TeamMemberViewSet)
router.register(r'leaderboards', LeaderboardViewSet)
router.register(r'challenges', ChallengeViewSet)

# API URLs
urlpatterns = [
    path('', include(router.urls)),
]
