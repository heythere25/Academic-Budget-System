<<<<<<< HEAD
=======
# # from django.shortcuts import render, redirect
# # from django.contrib.auth.models import User
# # from django.contrib.auth import authenticate, login, logout
# # from django.contrib.auth.decorators import login_required 

# # def register(request):
# #     if request.method == 'POST':
# #         username = request.POST.get('username')
# #         password = request.POST.get('password')

# #         if not username or not password:
# #             return render(request, 'register.html', {
# #                 'error': 'All fields are required.'
# #             })

# #         if User.objects.filter(username=username).exists():
# #             return render(request, 'register.html', {
# #                 'error': 'Username already exists.'
# #             })

# #         # Create user
# #         user = User.objects.create_user(username=username)
# #         user.set_password(password)
# #         user.save()

# #         # Show success message
# #         return render(request, 'register.html', {
# #             'success': 'User registered successfully.'
# #         })

# #     return render(request, 'register.html')


# # def login_page(request):
# #       if request.method == 'POST':
# #         username = request.POST.get('username')
# #         password = request.POST.get('password')

# #         if not User.objects.filter(username=username).exists():
# #          return render(request, 'login.html', {'error': 'Username does not exist.'})
        
# #         if User.objects.filter(username="Admin"):
# #             return render(request, 'master.html')

      
# #         user = authenticate(username=username, password=password)

# #         if user is None:
# #           return render(request, 'login.html', {'error': 'Invalid credentials.'})
# #         else:
# #          login(request, user)
# #          return redirect('/monitor/<str:username>/')

# #       return render(request, 'login.html')

# # def logout_page(request):
# #         logout(request)
# #         return redirect('/login/')


# # def monitor(request):
# #     if not request.user.is_authenticated:
# #         return redirect('login')

# #     # Fetch the user's monitor data
# #     # user_monitor_data = request.user.monitor_set.all()

# #     return render(request, 'monitor.html', {
# #         # 'user_monitor_data': user_monitor_data
# #     })

# # def get_monitor_details(request, username):
# #     try:
# #         department = monitor.objects.get(username=username)
# #     except department.DoesNotExist:
# #         return render(request, 'monitor.html', {'error': 'department not found'})

# #     # subjects = SubjectMarks.objects.filter(student=student)
# #     # total_marks = subjects.aggregate(total=Sum('marks'))['total'] or 0

# #     return render(request, 'monitor.html', {'department': department,})





# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.models import User
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required
# from .models import *  # assuming you have a custom Monitor model
# from datetime import datetime

# # REGISTER VIEW
# def register(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         if not username or not password:
#             return render(request, 'register.html', {
#                 'error': 'All fields are required.'
#             })

#         if User.objects.filter(username=username).exists():
#             return render(request, 'register.html', {
#                 'error': 'Username already exists.'
#             })

#         user = User.objects.create_user(username=username)
#         user.set_password(password)
#         user.save()

#         return render(request, 'register.html', {
#             'success': 'User registered successfully.'
#         })

#     return render(request, 'register.html')


# # LOGIN VIEW
# def login_page(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(username=username, password=password)

#         if user is None:
#             return render(request, 'login.html', {'error': 'Invalid credentials.'})

#         login(request, user)

#         if username.lower() == 'admin':  # Master login
#             return redirect('master_dashboard')  # create this route/view
#         else:  # Monitor login
#             return redirect('monitor_dashboard', username=username)  # dynamic username route

#     return render(request, 'login.html')


# # LOGOUT VIEW
# def logout_page(request):
#     logout(request)
#     return redirect('login')  # Use named URL




# # @login_required
# # def get_monitor_details(request, username):
# #     department = Monitor.objects.filter(user__username=username)
# #     proposals = Proposal.objects.filter(monitor__user__username=username)

# #     return render(request, 'monitor.html', {
# #         'department': department,
# #         'proposals': proposals,
# #         'username': username
# #     })

# @login_required
# def get_monitor_details(request, username):
#     department = Monitor.objects.filter(user__username=username)
#     proposals = Proposal.objects.filter(monitor__user__username=username)

#     # Get year from GET parameter
#     selected_year = request.GET.get('year')
#     if selected_year:
#         proposals = proposals.filter(date__year=selected_year)

#     # Get unique years from proposals
#     all_years = Proposal.objects.dates('date', 'year').distinct()

#     return render(request, 'monitor.html', {
#         'department': department,
#         'proposals': proposals,
#         'username': username,
#         'selected_year': selected_year,
#         'all_years': all_years
#     })
# # from datetime import datetime
# # from django.contrib.auth.decorators import login_required
# # from django.shortcuts import render
# # from .models import Monitor, Proposal

# # @login_required
# # def get_monitor_details(request, username):
# #     selected_year = request.GET.get('year')

# #     # Get departments (Monitors) for the user
# #     departments = Monitor.objects.filter(user__username=username)

# #     # If a year is selected, filter departments accordingly
# #     if selected_year:
# #         departments = departments.filter(year=selected_year)
# #         proposals = Proposal.objects.filter(monitor__in=departments)
# #     else:
# #         proposals = Proposal.objects.filter(monitor__in=departments)

# #     # All unique years from Monitor model (for filter dropdown)
# #     all_years = Monitor.objects.filter(user__username=username).values_list('year', flat=True).distinct().order_by('-year')

# #     return render(request, 'monitor.html', {
# #         'department': departments,
# #         'proposals': proposals,
# #         'selected_year': selected_year,
# #         'all_years': all_years,
# #         'username': username
# #     })


>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d








# @login_required
# def add_proposal(request, username):
#     if request.method == 'POST':
#         monitor = Monitor.objects.filter(user__username=username).first()
#         if not monitor:
#             return render(request, 'add_proposal.html', {
#                 'error': 'Department not found.',
#                 'username': username
#             })

#         description = request.POST.get('description')
#         sub_head = request.POST.get('sub_head')
#         amount = request.POST.get('amount')
#         date = request.POST.get('date')  # Match name used in your form

#         if not all([description, sub_head, amount, date]):
#             return render(request, 'add_proposal.html', {
#                 'error': 'All fields are required.',
#                 'username': username
#             })

#         # Create a new Proposal
#         Proposal.objects.create(
#             monitor=monitor,
#             description=description,
#             sub_head=sub_head,
#             amount=amount,
#             date=date
#         )

#         return redirect('monitor_dashboard', username=request.user.username)

#     return render(request, 'add_proposal.html', {'username': username})


# 📁 views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
<<<<<<< HEAD
from decimal import Decimal, InvalidOperation
from .models import *
from datetime import datetime
from collections import defaultdict
from django.db.models import Sum


=======
from django.http import FileResponse, HttpResponse
from .models import MajorHead, MinorHead, Monitor, Proposal, Expense

import io
from reportlab.pdfgen import canvas
import openpyxl

# === PDF Download ===
@login_required
def download_statement_pdf(request, username):
    monitor = Monitor.objects.filter(user__username=username).first()
    proposals = Proposal.objects.filter(monitor=monitor)

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 800, f"Budget Statement for {monitor.department_name}")

    y = 780
    for proposal in proposals:
        p.drawString(100, y, f"{proposal.proposal_id} | {proposal.minor_head} | {proposal.amount} | {proposal.date}")
        y -= 20
        if y < 50:
            p.showPage()
            y = 800

    p.showPage()
    p.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename="statement.pdf")

# === Excel Download ===
@login_required
def download_statement_excel(request, username):
    monitor = Monitor.objects.filter(user__username=username).first()
    proposals = Proposal.objects.filter(monitor=monitor)

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Budget Statement"

    ws.append(["Proposal ID", "Minor Head", "Amount", "Status", "Date"])

    for p in proposals:
        ws.append([p.proposal_id, str(p.minor_head), p.amount, p.status, p.date])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=statement.xlsx'

    wb.save(response)
    return response

# === View All Transactions ===
@login_required
def view_all_transactions(request, username):
    monitor = Monitor.objects.filter(user__username=username).first()
    proposals = Proposal.objects.filter(monitor=monitor)
    return render(request, 'view_all_transactions.html', {
        'proposals': proposals,
        'username': username
    })

# === Register ===
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not username or not password:
            return render(request, 'register.html', {'error': 'All fields are required.'})
<<<<<<< HEAD
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists.'})
        user = User.objects.create_user(username=username, password=password)
        return render(request, 'register.html', {'success': 'User registered successfully.'})
    return render(request, 'register.html')

=======

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists.'})

        user = User.objects.create_user(username=username)
        user.set_password(password)
        user.save()

        return render(request, 'register.html', {'success': 'User registered successfully.'})

    return render(request, 'register.html')

# === Login ===
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is None:
            return render(request, 'login.html', {'error': 'Invalid credentials.'})
        login(request, user)
<<<<<<< HEAD
        if user.is_staff or username.lower() == 'admin':
            return redirect('master_dashboard')
        return redirect('monitor_dashboard', username=username)
    return render(request, 'login.html')

=======

        if username.lower() == 'admin':
            return redirect('master_dashboard')
        else:
            return redirect('monitor_dashboard', username=username)

    return render(request, 'login.html')

# === Logout ===
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
def logout_page(request):
    logout(request)
    return redirect('login')

# === Monitor Dashboard ===
@login_required
def get_monitor_details(request, username):
<<<<<<< HEAD
    monitor = get_object_or_404(Monitor, user__username=username)
    Budget = MonitorBudget.objects.filter(monitor=monitor).first()
    proposals = Proposal.objects.filter(monitor=monitor)
    allocated_amount = Budget.allocated_amount if Budget else Decimal('0.00')
    used_amount = Budget.used_amount if Budget else Decimal('0.00')
    if allocated_amount and allocated_amount > 0:
     percent = int((used_amount / allocated_amount) * 100)
    else:
     percent = 0
    selected_year = request.GET.get('year')
    if selected_year:
        proposals = proposals.filter(date__year=selected_year)
        Budget = MonitorBudget.objects.filter(monitor=monitor, year=selected_year).first()
    all_years = proposals.dates('date', 'year').distinct()
=======
    department = Monitor.objects.filter(user__username=username)
    proposals = Proposal.objects.filter(monitor__user__username=username)
    selected_year = request.GET.get('year')
    if selected_year:
        proposals = proposals.filter(date__year=selected_year)
    all_years = Proposal.objects.dates('date', 'year').distinct()
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
    return render(request, 'monitor.html', {
        'Budget': Budget,
        'monitor': monitor,
        'proposals': proposals,
        'username': username,
        'selected_year': selected_year,
        'all_years': all_years,
        'budget_percent': percent,
    })
<<<<<<< HEAD



from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from collections import defaultdict
from decimal import Decimal
from .models import Monitor, MonitorBudget, Proposal, TotalBudget
from django.contrib import messages

# @login_required
# def get_master_details(request):
#     year = int(request.GET.get('year', datetime.now().year))

#     monitors = Monitor.objects.select_related('user').all()
#     budgets = MonitorBudget.objects.select_related('monitor').all()
#     proposals = Proposal.objects.filter(date__year=year).select_related('monitor')
#     monitor_budgets = MonitorBudget.objects.filter(year=year).select_related('monitor')
#     total_budgets = TotalBudget.objects.filter(year=year).first()

#     pending_count = Proposal.objects.filter(status='pending', date__year=year).count()
#     approved_count = Proposal.objects.filter(status='approved', date__year=year).count()

#     # Summary by monitor and year
#     summary = defaultdict(lambda: {
#         'allocated': Decimal('0.00'),
#         'used': Decimal('0.00'),
#         'remaining': Decimal('0.00'),
#         'proposals': []
#     })

#     # Count proposals by monitor
#     proposal_counts = defaultdict(int)
#     pending_counts = defaultdict(int)
#     approved_counts = defaultdict(int)

#     for proposal in proposals:
#         if proposal.monitor_id:
#             proposal_counts[proposal.monitor_id] += 1
#             if proposal.status == 'pending':
#                 pending_counts[proposal.monitor_id] += 1
#             elif proposal.status == 'approved':
#                 approved_counts[proposal.monitor_id] += 1

#         if proposal.date and proposal.date.year == year:
#             key = (proposal.monitor.id, proposal.date.year)
#             summary[key]['proposals'].append(proposal)

#     available_years = [2022, 2023, 2024, 2025]

#     context = {
#         'monitors': monitors,
#         'budgets': budgets,
#         'proposals': proposals,
#         'total_budgets': total_budgets,
#         'summary': summary,
#         'pending_count': pending_count,
#         'approved_count': approved_count,
#         'monitor_budgets': monitor_budgets,
#         'selected_year': year,
#         'available_years': available_years,
#         'proposal_counts': proposal_counts,
#         'pending_counts': pending_counts,
#         'approved_counts': approved_counts,
#     }

#     return render(request, 'master.html', context)


@login_required
def get_master_details(request):
    year = int(request.GET.get('year', datetime.now().year))

    monitors = Monitor.objects.select_related('user').all()
    budgets = MonitorBudget.objects.select_related('monitor').all()
    proposals = Proposal.objects.filter(date__year=year).select_related('monitor')
    monitor_budgets = MonitorBudget.objects.filter(year=year).select_related('monitor')
    total_budgets = TotalBudget.objects.filter(year=year).first()

    # Summing logic
    total_sanctioned = proposals.aggregate(total=Sum('amount'))['total'] or Decimal('0.00')
    total_approved = proposals.filter(status='approved').aggregate(total=Sum('approved_amount'))['total'] or Decimal('0.00')
    remaining_budget = (total_budgets.total_budget if total_budgets else Decimal('0.00')) - total_approved

    pending_count = proposals.filter(status='pending').count()
    approved_count = proposals.filter(status='approved').count()

    proposal_counts = defaultdict(int)
    pending_counts = defaultdict(int)
    approved_counts = defaultdict(int)

    sanctioned_amounts = defaultdict(lambda: Decimal("0.00"))
    for proposal in proposals:
     if proposal.monitor_id:
        sanctioned_amounts[proposal.monitor_id] += proposal.amount or Decimal("0.00")


    approved_amounts = defaultdict(lambda: Decimal("0.00"))
    for proposal in proposals.filter(status="approved"):
     if proposal.monitor_id:
        approved_amounts[proposal.monitor_id] += proposal.approved_amount or Decimal("0.00")

    for proposal in proposals:
        if proposal.monitor_id:
            proposal_counts[proposal.monitor_id] += 1
            if proposal.status == 'pending':
                pending_counts[proposal.monitor_id] += 1
            elif proposal.status == 'approved':
                approved_counts[proposal.monitor_id] += 1

    available_years = [2022, 2023, 2024, 2025]

    context = {
        'monitors': monitors,
        'budgets': budgets,
        'proposals': proposals,
        'total_budgets': total_budgets,
        'monitor_budgets': monitor_budgets,
        'selected_year': year,
        'available_years': available_years,
        'pending_count': pending_count,
        'approved_count': approved_count,
        'proposal_counts': proposal_counts,
        'pending_counts': pending_counts,
        'approved_counts': approved_counts,
        'total_sanctioned': total_sanctioned,
        'remaining_budget': remaining_budget,
        'approved_amounts': approved_amounts,
        'sanctioned_amounts': sanctioned_amounts
    }

    return render(request, 'master.html', context)






from django.db.models import Q

# @login_required
# def get_proposals(request):
#     year = int(request.GET.get('year', 2024))
#     subhead = request.GET.get('subhead')
#     status = request.GET.get('status')
#     date = request.GET.get('date')
#     department = request.GET.get('department')

#     proposals = Proposal.objects.filter(date__year=year).select_related('monitor')

#     # Apply filters
#     if subhead:
#         proposals = proposals.filter(sub_head=subhead)
#     if status:
#         proposals = proposals.filter(status=status)
#     if date:
#         proposals = proposals.filter(date=date)
#     if department:
#         proposals = proposals.filter(monitor__department_name=department)

#     # For dropdowns
#     unique_subheads = Proposal.objects.values_list('sub_head', flat=True).distinct()
#     unique_statuses = Proposal.objects.values_list('status', flat=True).distinct()
#     unique_dates = Proposal.objects.dates('date', 'day').distinct()
#     unique_departments = Monitor.objects.values_list('department_name', flat=True).distinct()

#     return render(request, 'Proposals.html', {
#         'proposals': proposals,
#         'selected_year': year,
#         'available_years': [2022, 2023, 2024, 2025],
#         'unique_subheads': unique_subheads,
#         'unique_statuses': unique_statuses,
#         'unique_dates': unique_dates,
#         'unique_departments': unique_departments,
#     })

@login_required
def get_proposals(request):
    from_date_str = request.GET.get('from_date')
    to_date_str = request.GET.get('to_date')
    subhead = request.GET.get('subhead')
    status = request.GET.get('status')
    department = request.GET.get('department')

    proposals = Proposal.objects.all().select_related('monitor')

    # Handle from_date and to_date
    from_date = datetime.strptime(from_date_str, "%Y-%m-%d").date() if from_date_str else None
    to_date = datetime.strptime(to_date_str, "%Y-%m-%d").date() if to_date_str else None

    if from_date and to_date:
        proposals = proposals.filter(date__range=(from_date, to_date))
        year = from_date.year
    elif from_date:
        proposals = proposals.filter(date__gte=from_date)
        year = from_date.year
    elif to_date:
        proposals = proposals.filter(date__lte=to_date)
        year = to_date.year
    else:
        year = int(request.GET.get('year', datetime.now().year))
        proposals = proposals.filter(date__year=year)

    if subhead:
        proposals = proposals.filter(sub_head=subhead)
    if status:
        proposals = proposals.filter(status=status)
    if department:
        proposals = proposals.filter(monitor__department_name=department)

    # For dropdowns
    unique_subheads = Proposal.objects.values_list('sub_head', flat=True).distinct()
    unique_statuses = Proposal.objects.values_list('status', flat=True).distinct()
    unique_dates = Proposal.objects.dates('date', 'day').distinct()
    unique_departments = Monitor.objects.values_list('department_name', flat=True).distinct()

    return render(request, 'Proposals.html', {
        'proposals': proposals,
        'selected_year': year,
        'available_years': [2022, 2023, 2024, 2025],
        'unique_subheads': unique_subheads,
        'unique_statuses': unique_statuses,
        'unique_dates': unique_dates,
        'unique_departments': unique_departments,
    })



# @login_required
# def approve_proposal(request, proposal_id):
#     proposal = get_object_or_404(Proposal, id=proposal_id)
#     if request.method == "POST" and proposal.status == 'pending':
#         proposal.status = 'approved'
#         proposal.save()
#         messages.success(request, f"Proposal {proposal.proposal_id} approved.")
#     return redirect(request.META.get('HTTP_REFERER', 'proposals'))
# @login_required
# def approve_proposal(request, proposal_id):
#     proposal = get_object_or_404(Proposal, id=proposal_id)

#     if request.method == "POST" and proposal.status == 'pending':
#         approved_amount_str = request.POST.get('approved_amount')

#         try:
#             approved_amount = Decimal(approved_amount_str)
#             if approved_amount <= 0:
#                 raise ValueError
#         except:
#             messages.error(request, "Please enter a valid approved amount.")
#             return redirect(request.META.get('HTTP_REFERER', 'proposals'))

#         # Optional: compare with proposal.amount and adjust
#         if approved_amount > proposal.amount:
#             messages.warning(request, f"Approved amount ₹{approved_amount} exceeds proposed amount ₹{proposal.amount}. Approval denied.")
#             return redirect(request.META.get('HTTP_REFERER', 'proposals'))

#         # Save approved amount (if needed) and change status
#         proposal.amount = approved_amount  # Overwriting with approved amount
#         proposal.status = 'approved'
#         proposal.save()

#         messages.success(request, f"Proposal {proposal.proposal_id} approved for ₹{approved_amount}.")
    
#     return redirect(request.META.get('HTTP_REFERER', 'proposals'))
@login_required
def approve_proposal(request, proposal_id):
    proposal = get_object_or_404(Proposal, id=proposal_id)

    if request.method == "POST" and proposal.status == 'pending':
        approved_amount_str = request.POST.get('approved_amount')

        try:
            approved_amount = Decimal(approved_amount_str)
            if approved_amount <= 0:
                raise ValueError
        except:
            messages.error(request, "Please enter a valid approved amount.")
            return redirect(request.META.get('HTTP_REFERER', 'proposals'))

        if approved_amount > proposal.amount:
            messages.warning(request, f"Approved amount ₹{approved_amount} exceeds proposed amount ₹{proposal.amount}. Approval denied.")
            return redirect(request.META.get('HTTP_REFERER', 'proposals'))

        # ✅ Save approved amount properly
        proposal.approved_amount = approved_amount
        proposal.status = 'approved'
        proposal.save()

        messages.success(request, f"Proposal {proposal.proposal_id} approved for ₹{approved_amount}.")

    return redirect(request.META.get('HTTP_REFERER', 'proposals'))






# @login_required
# def add_proposal(request, username):
#     monitor = get_object_or_404(Monitor, user__username=username)

#     if request.method == 'POST':
#         description = request.POST.get('description')
#         sub_head    = request.POST.get('sub_head')
#         date_str    = request.POST.get('date')

#         # Parse date
#         try:
#             date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
#         except (ValueError, TypeError):
#             return render(request, 'add_proposal.html', {
#                 'error': 'Enter a valid date (YYYY-MM-DD).',
#                 'username': username
#             })

#         # Parse amount
#         try:
#             amount = Decimal(request.POST.get('amount'))
#         except (InvalidOperation, TypeError):
#             return render(request, 'add_proposal.html', {
#                 'error': 'Amount must be a valid number.',
#                 'username': username
#             })

#         # Validate all fields present
#         if not all([description, sub_head, amount, date_obj]):
#             return render(request, 'add_proposal.html', {
#                 'error': 'All fields are required.',
#                 'username': username
#             })

#         # Create proposal
#         Proposal.objects.create(
#             monitor=monitor,
#             description=description,
#             sub_head=sub_head,
#             amount=amount,
#             date=date_obj
#         )

#         return redirect('monitor_dashboard', username=username)

#     # GET request
#     return render(request, 'add_proposal.html', {'username': username})



=======
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d

# === Add Proposal ===
@login_required
<<<<<<< HEAD
def add_proposal(request):
    monitors = Monitor.objects.all()

    if request.method == 'POST':
        description = request.POST.get('description')
        sub_head = request.POST.get('sub_head')
        monitor_id = request.POST.get('monitor')
        date_str = request.POST.get('date')

        try:
            date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            return render(request, 'add_proposal.html', {
                'error': 'Enter a valid date (YYYY-MM-DD).',
                'monitors': monitors
            })

        try:
            amount = Decimal(request.POST.get('amount'))
        except (InvalidOperation, TypeError):
            return render(request, 'add_proposal.html', {
                'error': 'Amount must be a valid number.',
                'monitors': monitors
            })

        if not all([description, sub_head, amount, date_obj, monitor_id]):
            return render(request, 'add_proposal.html', {
                'error': 'All fields are required.',
                'monitors': monitors
            })

        monitor = get_object_or_404(Monitor, id=monitor_id)
=======
def add_proposal(request, username):
    monitor = Monitor.objects.filter(user__username=username).first()
    if not monitor:
        return render(request, 'add_proposal.html', {
            'error': 'Department not found.',
            'username': username
        })

    if request.method == 'POST':
        description = request.POST.get('description')
        minor_head_id = request.POST.get('minor_head')
        amount = request.POST.get('amount')
        date = request.POST.get('date')

        if not all([description, minor_head_id, amount, date]):
            return render(request, 'add_proposal.html', {
                'error': 'All fields are required.',
                'username': username,
                'minor_heads': MinorHead.objects.all()
            })

        minor_head = MinorHead.objects.get(id=minor_head_id)
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d

        Proposal.objects.create(
            monitor=monitor,
            minor_head=minor_head,
            description=description,
            amount=amount,
            date=date_obj
        )

<<<<<<< HEAD
        return redirect('master_dashboard')

    return render(request, 'add_proposal.html', {'monitors': monitors})
=======
        return redirect('monitor_dashboard', username=username)

    return render(request, 'add_proposal.html', {
        'username': username,
        'minor_heads': MinorHead.objects.all()
    })

# === Master Dashboard ===
@login_required
def master_dashboard(request):
    majors = MajorHead.objects.all().prefetch_related('minorhead_set')
    return render(request, 'master.html', {'majors': majors})

# === Monitor Overview ===
@login_required
def monitor_dashboard(request):
    monitors = Monitor.objects.all().select_related('user')
    return render(request, 'monitor_overview.html', {'monitors': monitors})

# === Proposal List ===
@login_required
def proposal_list(request):
    proposals = Proposal.objects.all()
    return render(request, 'proposal_list.html', {'proposals': proposals})

# === Approve Proposal ===
@login_required
def approve_proposal(request, id):
    proposal = get_object_or_404(Proposal, id=id)
    proposal.status = 'approved'
    proposal.save()
    monitor = proposal.monitor
    monitor.used_amount += proposal.amount
    monitor.remaining_amount = monitor.allocated_amount - monitor.used_amount
    monitor.save()
    return redirect('proposal_list')

# === Reject Proposal ===
@login_required
def reject_proposal(request, id):
    proposal = get_object_or_404(Proposal, id=id)
    proposal.status = 'rejected'
    proposal.save()
    return redirect('proposal_list')
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d
