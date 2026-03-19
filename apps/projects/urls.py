from django.urls import path
from .views import (
    ProjectListView, ProjectDetailView, ProjectCreateView, 
    ProjectUpdateView, ProjectDeleteView,
    ProjectSubmitWorkView, ProjectApproveWorkView
)

urlpatterns = [
    path('', ProjectListView.as_view(), name='project_list'),
    path('new/', ProjectCreateView.as_view(), name='project_create'),
    path('<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),
    path('<int:pk>/edit/', ProjectUpdateView.as_view(), name='project_edit'),
    path('<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
    
    # V2 flow actions
    path('<int:pk>/submit_work/', ProjectSubmitWorkView.as_view(), name='project_submit_work'),
    path('<int:pk>/approve_work/', ProjectApproveWorkView.as_view(), name='project_approve_work'),
]
