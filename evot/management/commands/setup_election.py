from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import date, timedelta
from evot.models import PollStatus

class Command(BaseCommand):
    help = 'Set up initial election data'

    def handle(self, *args, **options):
        # Create or update PollStatus
        poll_status, created = PollStatus.objects.get_or_create(
            defaults={
                'is_published': True,
                'voting_date': date.today()
            }
        )
        
        if created:
            self.stdout.write(
                self.style.SUCCESS('Successfully created PollStatus with today as voting date')
            )
        else:
            self.stdout.write(
                self.style.SUCCESS('PollStatus already exists')
            )
        
        self.stdout.write(
            self.style.SUCCESS('Election setup completed!')
        )
