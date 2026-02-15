from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.db.models import Sum, Q
from .models import (
    UserProfile, Activity, Team, TeamMember, 
    Leaderboard, Challenge
)
from .serializers import (
    UserSerializer, UserProfileSerializer, ActivitySerializer,
    TeamSerializer, TeamMemberSerializer, LeaderboardSerializer,
    ChallengeSerializer, UserProfileDetailSerializer, TeamDetailSerializer
)


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for User management"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def register(self, request):
        """Register a new user"""
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        password_confirm = request.data.get('password_confirm')
        
        if not all([username, email, password, password_confirm]):
            return Response(
                {'error': 'All fields are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if password != password_confirm:
            return Response(
                {'error': 'Passwords do not match'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if User.objects.filter(username=username).exists():
            return Response(
                {'error': 'Username already exists'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        
        # Create user profile
        UserProfile.objects.create(user=user)
        
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def login(self, request):
        """Login user and return token"""
        username = request.data.get('username')
        password = request.data.get('password')
        
        user = get_object_or_404(User, username=username)
        if user.check_password(password):
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            })
        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user details"""
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class UserProfileViewSet(viewsets.ModelViewSet):
    """ViewSet for UserProfile management"""
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        """Use detail serializer for retrieve action"""
        if self.action == 'retrieve':
            return UserProfileDetailSerializer
        return UserProfileSerializer
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get current user's profile"""
        profile = UserProfile.objects.get(user=request.user)
        serializer = UserProfileDetailSerializer(profile)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def leaderboard(self, request):
        """Get leaderboard rankings"""
        profiles = UserProfile.objects.all().order_by('-total_points')[:100]
        serializer = UserProfileSerializer(profiles, many=True)
        return Response(serializer.data)


class ActivityViewSet(viewsets.ModelViewSet):
    """ViewSet for Activity management"""
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Return activities for the current user"""
        return Activity.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """Create activity for the current user"""
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def daily_summary(self, request):
        """Get today's activity summary"""
        from django.utils import timezone
        today = timezone.now().date()
        
        activities = Activity.objects.filter(
            user=request.user,
            created_at__date=today
        )
        
        total_duration = activities.aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
        total_calories = activities.aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
        total_points = activities.aggregate(Sum('points_earned'))['points_earned__sum'] or 0
        
        return Response({
            'date': today,
            'activities_count': activities.count(),
            'total_duration_minutes': total_duration,
            'total_calories': total_calories,
            'total_points': total_points,
            'activities': ActivitySerializer(activities, many=True).data
        })
    
    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Get activities grouped by type"""
        activity_type = request.query_params.get('type')
        
        if activity_type:
            activities = Activity.objects.filter(
                user=request.user,
                activity_type=activity_type
            )
        else:
            activities = Activity.objects.filter(user=request.user)
        
        serializer = ActivitySerializer(activities, many=True)
        return Response(serializer.data)


class TeamViewSet(viewsets.ModelViewSet):
    """ViewSet for Team management"""
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        """Use detail serializer for retrieve action"""
        if self.action == 'retrieve':
            return TeamDetailSerializer
        return TeamSerializer
    
    def perform_create(self, serializer):
        """Create team with current user as creator"""
        team = serializer.save(created_by=self.request.user)
        # Add creator as team captain
        TeamMember.objects.create(
            team=team,
            user=self.request.user,
            role='captain'
        )
    
    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        """Join a team"""
        team = self.get_object()
        
        # Check if user is already a member
        if TeamMember.objects.filter(team=team, user=request.user).exists():
            return Response(
                {'error': 'Already a member of this team'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        TeamMember.objects.create(team=team, user=request.user, role='member')
        serializer = TeamDetailSerializer(team)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def leave(self, request, pk=None):
        """Leave a team"""
        team = self.get_object()
        membership = get_object_or_404(TeamMember, team=team, user=request.user)
        membership.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=False, methods=['get'])
    def my_teams(self, request):
        """Get teams the current user is a member of"""
        teams = Team.objects.filter(members__user=request.user)
        serializer = TeamSerializer(teams, many=True)
        return Response(serializer.data)


class TeamMemberViewSet(viewsets.ModelViewSet):
    """ViewSet for TeamMember management"""
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    permission_classes = [permissions.IsAuthenticated]


class LeaderboardViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Leaderboard viewing"""
    queryset = Leaderboard.objects.all()
    serializer_class = LeaderboardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def individual(self, request):
        """Get individual leaderboard"""
        period = request.query_params.get('period', 'monthly')
        leaderboard = Leaderboard.objects.filter(
            leaderboard_type='individual',
            period=period
        ).order_by('rank')[:100]
        serializer = LeaderboardSerializer(leaderboard, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def teams(self, request):
        """Get team leaderboard"""
        period = request.query_params.get('period', 'monthly')
        leaderboard = Leaderboard.objects.filter(
            leaderboard_type='team',
            period=period
        ).order_by('rank')[:100]
        serializer = LeaderboardSerializer(leaderboard, many=True)
        return Response(serializer.data)


class ChallengeViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Challenge viewing"""
    queryset = Challenge.objects.filter(is_active=True)
    serializer_class = ChallengeSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get active challenges"""
        from django.utils import timezone
        challenges = Challenge.objects.filter(
            is_active=True,
            end_date__gte=timezone.now()
        ).order_by('difficulty')
        serializer = ChallengeSerializer(challenges, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Get challenges by activity type"""
        activity_type = request.query_params.get('type')
        
        if activity_type:
            challenges = Challenge.objects.filter(
                is_active=True,
                activity_type=activity_type
            )
        else:
            challenges = Challenge.objects.filter(is_active=True)
        
        serializer = ChallengeSerializer(challenges, many=True)
        return Response(serializer.data)
