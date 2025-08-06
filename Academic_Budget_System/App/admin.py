from django.contrib import admin
from .models import MajorHead, MinorHead, Monitor, Proposal, Expense

@admin.register(MajorHead)
class MajorHeadAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']

@admin.register(MinorHead)
class MinorHeadAdmin(admin.ModelAdmin):
    list_display = ['major_head', 'name', 'code', 'allocated_amount']

@admin.register(Monitor)
class MonitorAdmin(admin.ModelAdmin):
<<<<<<< HEAD
    list_display = ['user', 'department_name' ]

@admin.register(MonitorBudget)
class MonitorBudgetAdmin(admin.ModelAdmin):
    list_display = ['monitor', 'year', 'allocated_amount', 'used_amount', 'remaining_amount']
    list_filter = ['monitor', 'year']  # This adds a filter sidebar by monitor and year

@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ['proposal_id', 'monitor', 'sub_head', 'amount', 'status', 'date' , 'approved_amount']
    list_filter = ['monitor','date']  # This adds a filter sidebar by monitor

@admin.register(TotalBudget)    
class TotalBudgetAdmin(admin.ModelAdmin):
    list_display = ['year', 'total_budget']
    list_filter = ['year']
 

=======
    list_display = ['user', 'department_name', 'allocated_amount', 'used_amount', 'remaining_amount', 'year']

@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ['proposal_id', 'monitor', 'minor_head', 'amount', 'status', 'date']
    list_filter = ['monitor', 'minor_head', 'status']

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['proposal', 'description', 'amount', 'date']
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
