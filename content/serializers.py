"""Serializers used for API responses and schema generation."""

from rest_framework import serializers

from content import models


class SiteSettingsSerializer(serializers.ModelSerializer):
    """Serialize global site settings."""
    class Meta:
        model = models.SiteSettings
        fields = [
            "site_name",
            "tagline",
            "status",
            "version",
            "copyright_text",
            "footer_note",
            "extra_fields",
        ]


class NavItemSerializer(serializers.ModelSerializer):
    """Serialize navigation items."""
    class Meta:
        model = models.NavItem
        fields = ["id", "label", "url", "order", "extra_fields"]


class FooterLinkSerializer(serializers.ModelSerializer):
    """Serialize footer links."""
    class Meta:
        model = models.FooterLink
        fields = ["id", "label", "url", "order", "extra_fields"]


class FooterLinkGroupSerializer(serializers.ModelSerializer):
    """Serialize footer link groups with nested links."""
    links = FooterLinkSerializer(many=True)

    class Meta:
        model = models.FooterLinkGroup
        fields = ["id", "name", "order", "links", "extra_fields"]


class HeroSectionSerializer(serializers.ModelSerializer):
    """Serialize hero section content."""
    class Meta:
        model = models.HeroSection
        fields = [
            "id",
            "badge_text",
            "title",
            "accent_title",
            "subtitle",
            "primary_cta_label",
            "primary_cta_url",
            "secondary_cta_label",
            "secondary_cta_url",
            "extra_fields",
        ]


class StatItemSerializer(serializers.ModelSerializer):
    """Serialize stat/KPI items."""
    class Meta:
        model = models.StatItem
        fields = ["id", "label", "description", "icon_url", "order", "extra_fields"]


class RoadmapPhaseSerializer(serializers.ModelSerializer):
    """Serialize roadmap phases."""
    class Meta:
        model = models.RoadmapPhase
        fields = ["id", "year", "phase", "title", "description", "order", "extra_fields"]


class LeadershipMemberSerializer(serializers.ModelSerializer):
    """Serialize leadership members."""
    class Meta:
        model = models.LeadershipMember
        fields = [
            "id",
            "name",
            "role",
            "title",
            "bio",
            "avatar_url",
            "order",
            "extra_fields",
        ]


class NodeItemSerializer(serializers.ModelSerializer):
    """Serialize node/system cards."""
    class Meta:
        model = models.NodeItem
        fields = [
            "id",
            "name",
            "category",
            "description",
            "cta_label",
            "cta_url",
            "icon_url",
            "order",
            "extra_fields",
        ]


class ResearchLabSerializer(serializers.ModelSerializer):
    """Serialize research lab cards."""
    class Meta:
        model = models.ResearchLab
        fields = ["id", "name", "status", "category", "description", "order", "extra_fields"]


class FeedItemSerializer(serializers.ModelSerializer):
    """Serialize feed/transmission items."""
    class Meta:
        model = models.FeedItem
        fields = [
            "id",
            "date",
            "category",
            "title",
            "summary",
            "cta_label",
            "cta_url",
            "order",
            "extra_fields",
        ]


class LedgerMetricSerializer(serializers.ModelSerializer):
    """Serialize ledger metrics."""
    class Meta:
        model = models.LedgerMetric
        fields = [
            "id",
            "label",
            "value",
            "trend_label",
            "trend_value",
            "order",
            "extra_fields",
        ]


class FilingSerializer(serializers.ModelSerializer):
    """Serialize SEC filings."""
    class Meta:
        model = models.Filing
        fields = ["id", "code", "title", "date", "url", "order", "extra_fields"]


class ContactChannelSerializer(serializers.ModelSerializer):
    """Serialize contact channels."""
    class Meta:
        model = models.ContactChannel
        fields = ["id", "label", "value", "description", "order", "extra_fields"]


class JobBenefitSerializer(serializers.ModelSerializer):
    """Serialize job benefit cards."""
    class Meta:
        model = models.JobBenefit
        fields = ["id", "title", "description", "icon_url", "order", "extra_fields"]


class JobPositionSerializer(serializers.ModelSerializer):
    """Serialize job position entries."""
    class Meta:
        model = models.JobPosition
        fields = [
            "id",
            "title",
            "org",
            "department",
            "location",
            "node",
            "employment_type",
            "url",
            "order",
            "extra_fields",
        ]


class PolicySerializer(serializers.ModelSerializer):
    """Serialize policy/legal blocks."""
    class Meta:
        model = models.Policy
        fields = ["id", "title", "body", "icon", "order", "extra_fields"]


class TransmissionSerializer(serializers.ModelSerializer):
    """Terminal transmission form submission."""

    class Meta:
        model = models.Transmission
        fields = ["id", "name", "email", "subject_protocol", "transmission_content", "extra_fields"]


class TerminalPromptSerializer(serializers.ModelSerializer):
    """Serialize terminal mockup content. 4 main fields: label, value, description, icon_url."""
    class Meta:
        model = models.TerminalPrompt
        fields = ["id", "label", "value", "description", "icon_url", "extra_fields"]


class JobApplicationSerializer(serializers.ModelSerializer):
    """Job application submission. All fields mandatory. Resume: PDF only."""

    job_id = serializers.PrimaryKeyRelatedField(
        queryset=models.JobPosition.objects.filter(is_active=True),
        write_only=True,
    )

    class Meta:
        model = models.JobApplication
        fields = [
            "job_id",
            "name",
            "email",
            "subject_protocol",
            "transmission_content",
            "resume",
            "extra_fields",
        ]

    def validate_resume(self, value):
        if value and not value.name.lower().endswith(".pdf"):
            raise serializers.ValidationError("Only PDF format is supported for resume.")
        return value

    def create(self, validated_data):
        job_id = validated_data.pop("job_id")
        return models.JobApplication.objects.create(job=job_id, **validated_data)


class ContentBlockSerializer(serializers.ModelSerializer):
    """Serialize generic JSON content blocks."""
    class Meta:
        model = models.ContentBlock
        fields = ["id", "key", "description", "data", "updated_at", "extra_fields"]


class SitePayloadSerializer(serializers.Serializer):
    """Serialize full site payload for hydration."""
    settings = SiteSettingsSerializer()
    nav = NavItemSerializer(many=True)
    footer_groups = FooterLinkGroupSerializer(many=True)
    hero = HeroSectionSerializer(many=True)
    stats = StatItemSerializer(many=True)
    roadmap = RoadmapPhaseSerializer(many=True)
    leadership = LeadershipMemberSerializer(many=True)
    nodes = NodeItemSerializer(many=True)
    research_labs = ResearchLabSerializer(many=True)
    feed = FeedItemSerializer(many=True)
    ledger_metrics = LedgerMetricSerializer(many=True)
    filings = FilingSerializer(many=True)
    contact_channels = ContactChannelSerializer(many=True)
    job_benefits = JobBenefitSerializer(many=True)
    job_positions = JobPositionSerializer(many=True)
    policies = PolicySerializer(many=True)
    terminal = TerminalPromptSerializer(many=True)
