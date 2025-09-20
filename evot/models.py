from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class StudentRequest(models.Model):
    first_name = models.CharField(max_length=50, default='')
    last_name = models.CharField(max_length=50, default='')
    email = models.EmailField(unique=True)
    branch = models.CharField(max_length=100)
    password = models.CharField(max_length=128)  # Store hashed password
    otp = models.CharField(max_length=6, null=True, blank=True)
    is_approved = models.BooleanField(default=False)
    otp_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name

class PollStatus(models.Model):
    is_published = models.BooleanField(default=False)
    voting_date = models.DateField()

class Candidate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    student_id = models.CharField(max_length=50)
    branch = models.CharField(max_length=100)
    year = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    manifesto = models.TextField()
    photo = models.ImageField(upload_to='candidate_photos/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class VoteRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    candidate_index = models.IntegerField()
    tx_hash = models.CharField(max_length=100)
    voted_at = models.DateTimeField(auto_now_add=True)
    