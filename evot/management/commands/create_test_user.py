from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from evot.models import StudentRequest

class Command(BaseCommand):
    help = 'Create a test user for demonstration'

    def handle(self, *args, **options):
        # Create a test student request
        test_email = "test@example.com"
        test_password = "Test123!"
        
        # Check if user already exists
        if StudentRequest.objects.filter(email=test_email).exists():
            self.stdout.write(
                self.style.WARNING('Test user already exists!')
            )
            return
        
        # Create test student
        student = StudentRequest.objects.create(
            first_name="Test",
            last_name="User",
            email=test_email,
            branch="Computer Science",
            password=make_password(test_password),
            otp="123456",
            otp_verified=True,
            is_approved=True
        )
        
        # Create Django user
        user = User.objects.create_user(
            username=test_email,
            email=test_email,
            password=test_password
        )
        
        self.stdout.write(
            self.style.SUCCESS(f'Test user created successfully!')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Username: {test_email}')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Password: {test_password}')
        )
