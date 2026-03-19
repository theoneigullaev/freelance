from django.contrib import admin
from .models import Proposal

@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ('freelancer', 'project', 'price', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('freelancer__username', 'project__title')
