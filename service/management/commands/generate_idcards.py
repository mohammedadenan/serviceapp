from django.core.management.base import BaseCommand
from service.models import ProviderProfile
from service.idcard import generate_id_card


class Command(BaseCommand):
    help = "Regenerate provider ID cards"

    def handle(self, *args, **options):
        for profile in ProviderProfile.objects.all():
            try:
                if profile.id_card:
                    profile.id_card.delete(save=False)
                generate_id_card(profile)
                self.stdout.write(f"Updated: {profile.pk}")
            except Exception as e:
                self.stderr.write(f"Failed: {profile.pk} - {e}")