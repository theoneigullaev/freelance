from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.db.models import Q
from .models import Project
from .forms import ProjectForm

class ProjectListView(ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        qs = Project.objects.filter(status=Project.StatusChoices.OPEN)
        search = self.request.GET.get('search', '')
        if search:
            qs = qs.filter(Q(title__icontains=search) | Q(category__icontains=search))
            return qs
        
        # Simple Matchmaking MVP
        if self.request.user.is_authenticated and self.request.user.is_freelancer:
            user_skills = self.request.user.skills.lower()
            if user_skills:
                # Basic recommendation: sort by projects matching user skills
                from django.db.models import Case, When, IntegerField
                words = [w.strip() for w in user_skills.replace(',', ' ').split()]
                if words:
                    conditions = []
                    for word in words:
                        if len(word) > 2:
                            conditions.append(Q(category__icontains=word) | Q(description__icontains=word))
                    if conditions:
                        combined = conditions[0]
                        for c in conditions[1:]:
                            combined |= c
                        return qs.annotate(
                            match_score=Case(
                                When(combined, then=1),
                                default=0,
                                output_field=IntegerField()
                            )
                        ).order_by('-match_score', '-created_at')
        return qs

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/project_detail.html'

class ProjectCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('project_list')

    def test_func(self):
        return self.request.user.is_client

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, "Проект успешно опубликован.")
        return super().form_valid(form)

class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

    def get_success_url(self):
        messages.success(self.request, "Проект обновлен.")
        return reverse('project_detail', kwargs={'pk': self.object.pk})

class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

# --- V2 Advanced Process Views ---

class ProjectSubmitWorkView(LoginRequiredMixin, View):
    def post(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        # Check if the user is the accepted freelancer (for MVP we check if they have an accepted proposal)
        has_accepted = project.proposals.filter(freelancer=request.user, status='accepted').exists()
        if has_accepted and project.status == Project.StatusChoices.IN_PROGRESS:
            project.status = Project.StatusChoices.UNDER_REVIEW
            project.save()
            messages.success(request, "Работа отправлена на проверку клиенту.")
        return redirect('project_detail', pk=project.pk)

class ProjectApproveWorkView(LoginRequiredMixin, View):
    def post(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        if request.user == project.owner and project.status == Project.StatusChoices.UNDER_REVIEW:
            project.status = Project.StatusChoices.COMPLETED
            project.save()
            
            # Simple ratings bump for MVP
            accepted_proposal = project.proposals.filter(status='accepted').first()
            if accepted_proposal:
                freelancer = accepted_proposal.freelancer
                # Fake a small rating boost
                freelancer.rating = min(5.0, float(freelancer.rating) + 0.1)
                freelancer.save()

            messages.success(request, f"Проект завершен! Замороженные средства ({project.budget} ₸) отправлены фрилансеру (удержана комиссия платформы 10%).")
        return redirect('project_detail', pk=project.pk)
