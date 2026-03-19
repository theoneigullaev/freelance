from django.urls import path
from . import views

urlpatterns = [
    path('create/<int:project_id>/', views.ProposalCreateView.as_view(), name='proposal_create'),
    path('<int:pk>/accept/', views.ProposalAcceptView.as_view(), name='proposal_accept'),
    path('<int:pk>/reject/', views.ProposalRejectView.as_view(), name='proposal_reject'),
]
