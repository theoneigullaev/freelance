from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import CreateView, View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from .models import Proposal
from apps.projects.models import Project
from .forms import ProposalForm

class ProposalCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Proposal
    form_class = ProposalForm
    template_name = 'proposals/proposal_form.html'

    def test_func(self):
        return self.request.user.is_freelancer

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(Project, pk=self.kwargs['project_id'])
        return context

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs['project_id'])
        if Proposal.objects.filter(project=project, freelancer=self.request.user).exists():
            messages.error(self.request, "Вы уже откликались на этот проект.")
            return redirect('project_detail', pk=project.pk)
            
        form.instance.project = project
        form.instance.freelancer = self.request.user
        messages.success(self.request, "Отклик успешно отправлен!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.kwargs['project_id']})

class ProposalAcceptView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        proposal = get_object_or_404(Proposal, pk=self.kwargs['pk'])
        return self.request.user == proposal.project.owner

    def post(self, request, pk):
        proposal = get_object_or_404(Proposal, pk=pk)
        proposal.status = Proposal.StatusChoices.ACCEPTED
        proposal.save()
        
        project = proposal.project
        project.status = Project.StatusChoices.IN_PROGRESS
        project.save()
        
        Proposal.objects.filter(project=project, status=Proposal.StatusChoices.PENDING).update(status=Proposal.StatusChoices.REJECTED)
        
        messages.success(request, f"Вы выбрали исполнителя ({proposal.freelancer.username})! Бюджет проекта безопасно заморожен на счету платформы (Escrow).")
        return redirect('project_detail', pk=proposal.project.pk)

class ProposalRejectView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        proposal = get_object_or_404(Proposal, pk=self.kwargs['pk'])
        return self.request.user == proposal.project.owner

    def post(self, request, pk):
        proposal = get_object_or_404(Proposal, pk=pk)
        proposal.status = Proposal.StatusChoices.REJECTED
        proposal.save()
        messages.info(request, f"Вы отклонили отклик от {proposal.freelancer.username}.")
        return redirect('project_detail', pk=proposal.project.pk)
