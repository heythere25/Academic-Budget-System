# from django.db.models.signals import post_save, post_delete
# from django.dispatch import receiver
# from .models import Proposal, Monitor
# from decimal import Decimal
# from django.db.models import Sum


# from django.db.models import Sum
# from decimal import Decimal
# from django.db.models.signals import post_save, post_delete
# from django.dispatch import receiver
# from .models import Proposal, Monitor

# @receiver([post_save, post_delete], sender=Proposal)
# def update_remaining_amount(sender, instance, **kwargs):
#     monitor = instance.monitor
#     # ✅ Only sum amounts where status is 'approved'
#     total_used = Proposal.objects.filter(
#         monitor=monitor,
#         status='approved'
#     ).aggregate(Sum('amount'))['amount__sum'] or Decimal('0.00')

#     monitor.used_amount = total_used
#     monitor.remaining_amount = monitor.allocated_amount - total_used
#     monitor.save(update_fields=['used_amount', 'remaining_amount'])



# signals.py
from decimal import Decimal
from django.db.models import Sum
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Proposal, MonitorBudget

@receiver(post_save, sender=Proposal)
def update_monitor_budget(sender, instance, created, **kwargs):
    monitor = instance.monitor

    # Ensure 'date' is a date object, not a string
    if not hasattr(instance.date, 'year'):
        return

    year = instance.date.year

    # Retrieve or create the corresponding MonitorBudget for that year
    mb, _ = MonitorBudget.objects.get_or_create(
        monitor=monitor,
        year=year,
        defaults={'allocated_amount': Decimal('0.00'), 'used_amount': Decimal('0.00')}
    )

    # Sum all approved proposal amounts for that monitor and year
    agg = Proposal.objects.filter(
        monitor=monitor,
        date__year=year,
        status='approved'
    ).aggregate(total=Sum('amount'))
    total_used = agg['total'] or Decimal('0.00')

    # Update and save the MonitorBudget
    mb.used_amount = total_used
    mb.remaining_amount = mb.allocated_amount - total_used
    mb.save()
