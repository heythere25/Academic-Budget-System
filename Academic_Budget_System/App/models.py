


# # from django.db import models
# # from django.contrib.auth.models import User
# # from decimal import Decimal

# <<<<<<< HEAD
# =======
# # class MajorHead(models.Model):
# #     name = models.CharField(max_length=100)
# #     code = models.CharField(max_length=20)

# #     def __str__(self):
# #         return f"{self.name} ({self.code})"

# # class MinorHead(models.Model):
# #     major_head = models.ForeignKey(MajorHead, on_delete=models.CASCADE)
# #     name = models.CharField(max_length=100)
# #     code = models.CharField(max_length=20)
# #     allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

# #     def __str__(self):
# #         return f"{self.name} ({self.code})"


# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
# # class Monitor(models.Model):
# #     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
# #     department_name = models.CharField(max_length=100, null=True, blank=True)
# #     allocated_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.00)
# #     used_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.00)
# #     remaining_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.00)
# #     year = models.IntegerField(null=True, blank=True)

# #     def __str__(self):
# #         return f"{self.department_name} ({self.user.username})"


# # class Proposal(models.Model):
# #     monitor = models.ForeignKey(Monitor, on_delete=models.CASCADE)
# #     proposal_id = models.CharField(max_length=50, blank=True, null=True)

# #     description = models.TextField(null=True, blank=True)
# #     sub_head = models.CharField(max_length=6, null=True, blank=True)
# #     amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

# #     status = models.CharField(
# #         max_length=20,
# #         choices=[
# #             ('pending', 'Pending'),
# #             ('approved', 'Approved'),
# #             ('rejected', 'Rejected')
# #         ],
# #         default='pending'
# #     )
# #     date = models.DateField(null=True, blank=True)

# #     def save(self, *args, **kwargs):
# #         if not self.proposal_id and self.sub_head:
# #             last_number = Proposal.objects.filter(monitor=self.monitor).count() + 1
# #             self.proposal_id = f"{last_number}_{self.sub_head}"
# #         super().save(*args, **kwargs)

# #     def __str__(self):
# #         return f"{self.proposal_id} - {self.status}"


# # from . import signals



# <<<<<<< HEAD

# =======
# # 📁 models.py
# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d

# from django.db import models
# from django.contrib.auth.models import User
# from decimal import Decimal

# # === Major Head ===
# class MajorHead(models.Model):
#     name = models.CharField(max_length=100)
#     code = models.CharField(max_length=20)

#     def __str__(self):
#         return f"{self.name} ({self.code})"

# # === Minor Head ===
# class MinorHead(models.Model):
#     major_head = models.ForeignKey(MajorHead, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     code = models.CharField(max_length=20)
#     allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

#     def __str__(self):
#         return f"{self.name} ({self.code})"

# # === Monitor ===
# class Monitor(models.Model):
#     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
#     department_name = models.CharField(max_length=100, null=True, blank=True)
# <<<<<<< HEAD
# =======
#     allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
#     used_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
#     remaining_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
#     year = models.IntegerField(null=True, blank=True)
# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d

#     def __str__(self):
#         return f"{self.department_name} ({self.user.username})"

# <<<<<<< HEAD



# =======
# # === Proposal ===
# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
# class Proposal(models.Model):
#     monitor = models.ForeignKey(Monitor, on_delete=models.CASCADE)
#     minor_head = models.ForeignKey(MinorHead, on_delete=models.SET_NULL, null=True, blank=True)
#     proposal_id = models.CharField(max_length=50, blank=True, null=True)
#     description = models.TextField(null=True, blank=True)
# <<<<<<< HEAD
#     sub_head = models.CharField(max_length=6, null=True, blank=True)
#     amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
#     approved_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # New field
# =======
#     amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
#     status = models.CharField(
#         max_length=20,
#         choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
#         default='pending'
#     )
#     date = models.DateField(null=True, blank=True)
#     # year = date.year

#     def save(self, *args, **kwargs):
# <<<<<<< HEAD
#         if not self.proposal_id and self.sub_head:
#             count = Proposal.objects.filter(monitor=self.monitor).count() + 1
#             self.proposal_id = f"{count}_{self.sub_head}"
# =======
#         if not self.proposal_id and self.minor_head:
#             last_number = Proposal.objects.filter(monitor=self.monitor).count() + 1
#             self.proposal_id = f"{last_number}_{self.minor_head.code}"
# >>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.proposal_id} - {self.status}"

# # === Expense (optional) ===
# class Expense(models.Model):
#     proposal = models.ForeignKey(Proposal, on_delete=models.SET_NULL, null=True, blank=True)
#     description = models.TextField()
#     amount = models.DecimalField(max_digits=12, decimal_places=2)
#     date = models.DateField()

#     def __str__(self):
#         return f"Expense for {self.proposal} - {self.amount}"

# class TotalBudget(models.Model):
#     total_budget = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
#     year = models.IntegerField(null=True, blank=True)

#     def __str__(self):
#         return f"{self.year}: {self.total_budget}"


# class MonitorBudget(models.Model):
#     monitor = models.ForeignKey(Monitor, on_delete=models.CASCADE, related_name='budgets')
#     allocated_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
#     used_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
#     remaining_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
#     year = models.IntegerField(null=True, blank=True)

#     def save(self, *args, **kwargs):
#         self.remaining_amount = self.allocated_amount - self.used_amount
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.monitor.department_name} - {self.year}"
    
#     @property
#     def latest_budget(self):
#      return self.allocated_amount.order_by('-year').first()







from django.db import models
from django.contrib.auth.models import User
from decimal import Decimal

# === Major Head ===
class MajorHead(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.code})"

# === Minor Head ===
class MinorHead(models.Model):
    major_head = models.ForeignKey(MajorHead, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20)
    allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.name} ({self.code})"

# === Monitor ===
class Monitor(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    department_name = models.CharField(max_length=100, null=True, blank=True)
    allocated_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    used_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    remaining_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.department_name} ({self.user.username})"

# === Proposal ===
class Proposal(models.Model):
    monitor = models.ForeignKey(Monitor, on_delete=models.CASCADE)
    minor_head = models.ForeignKey(MinorHead, on_delete=models.SET_NULL, null=True, blank=True)
    proposal_id = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField(null=True, blank=True)
    sub_head = models.CharField(max_length=6, null=True, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    approved_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
        default='pending'
    )
    date = models.DateField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.proposal_id:
            if self.sub_head:
                count = Proposal.objects.filter(monitor=self.monitor).count() + 1
                self.proposal_id = f"{count}_{self.sub_head}"
            elif self.minor_head:
                count = Proposal.objects.filter(monitor=self.monitor).count() + 1
                self.proposal_id = f"{count}_{self.minor_head.code}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.proposal_id} - {self.status}"

# === Expense (optional) ===
class Expense(models.Model):
    proposal = models.ForeignKey(Proposal, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField()

    def __str__(self):
        return f"Expense for {self.proposal} - {self.amount}"

class TotalBudget(models.Model):
    total_budget = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.year}: {self.total_budget}"

class MonitorBudget(models.Model):
    monitor = models.ForeignKey(Monitor, on_delete=models.CASCADE, related_name='budgets')
    allocated_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    used_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    remaining_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    year = models.IntegerField(null=True, blank=True)

    def save(self, *args, **kwargs):
        self.remaining_amount = self.allocated_amount - self.used_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.monitor.department_name} - {self.year}"

    @property
    def latest_budget(self):
        return self.allocated_amount.order_by('-year').first()
