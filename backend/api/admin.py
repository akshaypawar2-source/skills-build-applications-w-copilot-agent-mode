from django.contrib import admin
from .models import (
    UserProfile, Activity, Team, TeamMember, 
    Leaderboard, Challenge
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_level', 'total_points', 'created_at')
    list_filter = ('activity_level', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('total_points', 'created_at', 'updated_at')


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'duration_minutes', 'calories_burned', 'points_earned', 'created_at')
    list_filter = ('activity_type', 'created_at')
    search_fields = ('user__username',)
    readonly_fields = ('points_earned', 'created_at')


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_by', 'total_points', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'created_by__username')
    readonly_fields = ('total_points', 'created_at', 'updated_at')


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('team', 'user', 'role', 'joined_at')
    list_filter = ('role', 'joined_at')
    search_fields = ('team__name', 'user__username')
    readonly_fields = ('joined_at',)


@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ('rank', 'leaderboard_type', 'period', 'points', 'user', 'team', 'updated_at')
    list_filter = ('leaderboard_type', 'period', 'updated_at')
    search_fields = ('user__username', 'team__name')
    readonly_fields = ('updated_at',)


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ('name', 'difficulty', 'activity_type', 'reward_points', 'is_active', 'start_date', 'end_date')
    list_filter = ('difficulty', 'activity_type', 'is_active', 'start_date', 'end_date')
    search_fields = ('name',)
    readonly_fields = ('created_at',)
