"""
URL configuration for Academic_Budget_System project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
# from django.urls import path
# from App.views import *

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('register/', register,name='register'),
#     path('login/', login_page, name='login'),
#     path('logout/', logout_page, name='logout'),
#     path('monitor/', monitor, name='monitor'),
#     path('monitor/<str:username>/', get_monitor_details, name='get_monitor_details'),
# ]



# from django.urls import path
# from App.views import *

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('register/', register, name='register'),
#     path('login/', login_page, name='login'),
#     path('logout/', logout_page, name='logout'),
#     path('monitor/<str:username>/', get_monitor_details, name='monitor_dashboard'),
#     path('add_proposal/<str:username>/', add_proposal, name='add_proposal'),
#     # path('master/', some_master_view, name='master_dashboard'),  # Add this view
#     # path('add_proposal/<str:username>/', add_proposal, name='add_proposal'),
    

# ]

# 📁 urls.py

from django.contrib import admin
from django.urls import path
from App.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', register, name='register'),
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('monitor/<str:username>/', get_monitor_details, name='monitor_dashboard'),
<<<<<<< HEAD
    # path('add_proposal/<str:username>/', add_proposal, name='add_proposal'),
    path('add_proposal/', add_proposal, name='add_proposal'),

    path('master/', get_master_details, name='master_dashboard'),
    path('proposals/', get_proposals, name='proposals'),
    path('proposals/approve/<int:proposal_id>/', approve_proposal, name='approve_proposal'),
    # path('master/', some_master_view, name='master_dashboard'),  # Add this view
    # path('add_proposal/<str:username>/', add_proposal, name='add_proposal'),
    
=======
    path('add_proposal/<str:username>/', add_proposal, name='add_proposal'),
    path('master/', master_dashboard, name='master_dashboard'),
    path('monitor/', monitor_dashboard, name='monitor_overview'),
    path('proposals/', proposal_list, name='proposal_list'),
    path('approve/<int:id>/', approve_proposal, name='approve_proposal'),
    path('reject/<int:id>/', reject_proposal, name='reject_proposal'),
    path('download_statement_pdf/<str:username>/', download_statement_pdf, name='download_statement_pdf'),
    path('download_statement_excel/<str:username>/', download_statement_excel, name='download_statement_excel'),
    path('view_all_transactions/<str:username>/', view_all_transactions, name='view_all_transactions'),
>>>>>>> 4fda9b4feda2172e63dfeb964a966412cf39799d

]


