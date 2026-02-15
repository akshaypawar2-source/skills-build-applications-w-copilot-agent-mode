from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class UserProfile(models.Model):
    """Extended user profile for OctoFit Tracker"""
    ACTIVITY_LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True)
    profile_picture = models.URLField(blank=True, null=True)
    activity_level = models.CharField(
        max_length=20,
        choices=ACTIVITY_LEVEL_CHOICES,
        default='beginner'
    )
    total_points = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} Profile"


class Activity(models.Model):
    """Activity logging model for fitness tracking"""
    ACTIVITY_TYPE_CHOICES = [
        ('running', 'Running'),
        ('walking', 'Walking'),
        ('cycling', 'Cycling'),
        ('strength_training', 'Strength Training'),
        ('swimming', 'Swimming'),
        ('yoga', 'Yoga'),
        ('other', 'Other'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activities')
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPE_CHOICES)
    duration_minutes = models.IntegerField(validators=[MinValueValidator(1)])  # in minutes
    distance_km = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0)])  # optional
    calories_burned = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    notes = models.TextField(blank=True, null=True)
    points_earned = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.activity_type} on {self.created_at.date()}"


class Team(models.Model):
    """Team model for group fitness competitions"""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_teams')
    team_picture = models.URLField(blank=True, null=True)
    total_points = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-total_points']
    
    def __str__(self):
        return self.name


class TeamMember(models.Model):
    """Join table for users and teams"""
    ROLE_CHOICES = [
        ('member', 'Member'),
        ('captain', 'Captain'),
    ]
    
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='team_memberships')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    joined_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('team', 'user')
        ordering = ['-joined_at']
    
    def __str__(self):
        return f"{self.user.username} in {self.team.name}"


class Leaderboard(models.Model):
    """Leaderboard entries for tracking rankings"""
    LEADERBOARD_TYPE_CHOICES = [
        ('individual', 'Individual'),
        ('team', 'Team'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='leaderboard_entries')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, null=True, blank=True, related_name='leaderboard_entries')
    leaderboard_type = models.CharField(max_length=20, choices=LEADERBOARD_TYPE_CHOICES)
    rank = models.IntegerField(validators=[MinValueValidator(1)])
    points = models.IntegerField(validators=[MinValueValidator(0)])
    period = models.CharField(max_length=20, default='monthly')  # daily, weekly, monthly, yearly
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['rank']
        unique_together = ('user', 'team', 'leaderboard_type', 'period')
    
    def __str__(self):
        if self.user:
            return f"{self.user.username} - Rank {self.rank}"
        return f"{self.team.name} - Rank {self.rank}"


class Challenge(models.Model):
    """Fitness challenges for motivation"""
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]
    
    name = models.CharField(max_length=100)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    target_value = models.IntegerField(validators=[MinValueValidator(1)])  # e.g., 10 km for running
    reward_points = models.IntegerField(validators=[MinValueValidator(1)])
    activity_type = models.CharField(max_length=20, choices=Activity.ACTIVITY_TYPE_CHOICES)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

