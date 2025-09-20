from django.contrib import admin
from .models import StudentRequest, PollStatus, Candidate, VoteRecord

@admin.register(StudentRequest)
class StudentRequestAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'branch', 'is_approved', 'otp_verified', 'created_at']
    list_filter = ['is_approved', 'otp_verified', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'branch']

@admin.register(PollStatus)
class PollStatusAdmin(admin.ModelAdmin):
    list_display = ['is_published', 'voting_date']
    
@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['name', 'student_id', 'branch', 'year', 'is_active']
    list_filter = ['branch', 'year', 'is_active']
    search_fields = ['name', 'student_id', 'email']

@admin.register(VoteRecord)
class VoteRecordAdmin(admin.ModelAdmin):
    list_display = ['user', 'candidate_index', 'tx_hash', 'voted_at']
    list_filter = ['voted_at']
    search_fields = ['user__username', 'tx_hash']
