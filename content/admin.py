"""Admin registrations for content models."""

from django.contrib import admin

from content import models


class BaseContentAdmin(admin.ModelAdmin):
    """Ensure extra_fields appears at the bottom of the form."""

    def get_fields(self, request, obj=None):
        fields = list(super().get_fields(request, obj))
        if "extra_fields" in fields:
            fields = [field for field in fields if field != "extra_fields" and field != "is_active"]
            fields.append("extra_fields")
            fields.append("is_active")
        return fields


admin.site.register(models.SiteSettings, BaseContentAdmin)
admin.site.register(models.NavItem, BaseContentAdmin)
admin.site.register(models.FooterLinkGroup, BaseContentAdmin)
admin.site.register(models.FooterLink, BaseContentAdmin)
admin.site.register(models.HeroSection, BaseContentAdmin)
admin.site.register(models.StatItem, BaseContentAdmin)
admin.site.register(models.RoadmapPhase, BaseContentAdmin)
admin.site.register(models.LeadershipMember, BaseContentAdmin)
admin.site.register(models.NodeItem, BaseContentAdmin)
admin.site.register(models.ResearchLab, BaseContentAdmin)
admin.site.register(models.FeedItem, BaseContentAdmin)
admin.site.register(models.LedgerMetric, BaseContentAdmin)
admin.site.register(models.Filing, BaseContentAdmin)
admin.site.register(models.ContactChannel, BaseContentAdmin)
admin.site.register(models.JobBenefit, BaseContentAdmin)
admin.site.register(models.JobPosition, BaseContentAdmin)


class JobApplicationAdmin(admin.ModelAdmin):
    """JobApplication has no is_active - only extra_fields at bottom."""

    def get_fields(self, request, obj=None):
        fields = list(super().get_fields(request, obj))
        if "extra_fields" in fields:
            fields = [f for f in fields if f != "extra_fields"]
            fields.append("extra_fields")
        return fields


admin.site.register(models.JobApplication, JobApplicationAdmin)
admin.site.register(models.Policy, BaseContentAdmin)


@admin.register(models.Transmission)
class TransmissionAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "subject_protocol", "created_at"]
    search_fields = ["name", "email", "subject_protocol"]
    def get_fields(self, request, obj=None):
        fields = list(super().get_fields(request, obj))
        if "extra_fields" in fields:
            fields = [f for f in fields if f != "extra_fields"]
            fields.append("extra_fields")
        return fields

admin.site.register(models.TerminalPrompt, BaseContentAdmin)
admin.site.register(models.ContentBlock, BaseContentAdmin)
