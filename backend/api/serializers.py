from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    UserProfile, Activity, Team, TeamMember, 
    Leaderboard, Challenge
)


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for UserProfile model"""
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'user', 'bio', 'profile_picture', 'activity_level',
            'total_points', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_points']


class ActivitySerializer(serializers.ModelSerializer):
    """Serializer for Activity model"""
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Activity
        fields = [
            'id', 'user', 'activity_type', 'duration_minutes', 'distance_km',
            'calories_burned', 'notes', 'points_earned', 'created_at'
        ]
        read_only_fields = ['id', 'created_at', 'user', 'points_earned']


class TeamMemberSerializer(serializers.ModelSerializer):
    """Serializer for TeamMember model"""
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = TeamMember
        fields = ['id', 'team', 'user', 'role', 'joined_at']
        read_only_fields = ['id', 'joined_at']


class TeamSerializer(serializers.ModelSerializer):
    """Serializer for Team model"""
    created_by = UserSerializer(read_only=True)
    members = TeamMemberSerializer(many=True, read_only=True, source='members')
    member_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Team
        fields = [
            'id', 'name', 'description', 'created_by', 'team_picture',
            'total_points', 'is_active', 'members', 'member_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'members', 'total_points']
    
    def get_member_count(self, obj):
        return obj.members.count()


class LeaderboardSerializer(serializers.ModelSerializer):
    """Serializer for Leaderboard model"""
    user = UserSerializer(read_only=True)
    team = TeamSerializer(read_only=True)
    
    class Meta:
        model = Leaderboard
        fields = [
            'id', 'user', 'team', 'leaderboard_type', 'rank', 'points',
            'period', 'updated_at'
        ]
        read_only_fields = ['id', 'updated_at']


class ChallengeSerializer(serializers.ModelSerializer):
    """Serializer for Challenge model"""
    class Meta:
        model = Challenge
        fields = [
            'id', 'name', 'description', 'difficulty', 'target_value',
            'reward_points', 'activity_type', 'start_date', 'end_date',
            'is_active', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


# Combined/Extended Serializers for detailed views

class UserProfileDetailSerializer(serializers.ModelSerializer):
    """Extended serializer for detailed user profile"""
    user = UserSerializer(read_only=True)
    activities = ActivitySerializer(many=True, read_only=True, source='user.activities')
    team_memberships = TeamMemberSerializer(many=True, read_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'id', 'user', 'bio', 'profile_picture', 'activity_level',
            'total_points', 'activities', 'team_memberships',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_points']


class TeamDetailSerializer(serializers.ModelSerializer):
    """Extended serializer for detailed team info"""
    created_by = UserSerializer(read_only=True)
    members = TeamMemberSerializer(many=True, read_only=True)
    
    class Meta:
        model = Team
        fields = [
            'id', 'name', 'description', 'created_by', 'team_picture',
            'total_points', 'is_active', 'members',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_points']
