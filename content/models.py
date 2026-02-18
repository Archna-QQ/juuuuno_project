"""Database models for JUUUNO site content blocks and sections."""

from django.db import models


class TimeStampedModel(models.Model):
    """Abstract base with created/updated timestamps."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    extra_fields = models.JSONField(
        default=dict,
        blank=True,
        help_text="Custom key/value data for ad-hoc fields.",
    )

    class Meta:
        abstract = True


class SiteSettings(TimeStampedModel):
    """Global site metadata used across pages and footer."""
    site_name = models.CharField(max_length=120, default="JUUUNO")
    tagline = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=40, blank=True)
    version = models.CharField(max_length=20, blank=True)
    copyright_text = models.CharField(max_length=255, blank=True)
    footer_note = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return self.site_name


class NavItem(TimeStampedModel):
    """Top navigation item."""
    label = models.CharField(max_length=80)
    url = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label


class FooterLinkGroup(TimeStampedModel):
    """Footer column/group label."""
    name = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name


class FooterLink(TimeStampedModel):
    """Link within a footer group."""
    group = models.ForeignKey(
        FooterLinkGroup, on_delete=models.CASCADE, related_name="links"
    )
    label = models.CharField(max_length=80)
    url = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label


class HeroSection(TimeStampedModel):
    """Homepage hero copy and CTAs."""
    badge_text = models.CharField(max_length=120, blank=True)
    title = models.CharField(max_length=120)
    accent_title = models.CharField(max_length=120, blank=True)
    subtitle = models.TextField(blank=True)
    primary_cta_label = models.CharField(max_length=80, blank=True)
    primary_cta_url = models.CharField(max_length=255, blank=True)
    secondary_cta_label = models.CharField(max_length=80, blank=True)
    secondary_cta_url = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.title


class StatItem(TimeStampedModel):
    """Homepage KPI/stat block."""
    label = models.CharField(max_length=80)
    description = models.TextField(blank=True)
    icon_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label


class RoadmapPhase(TimeStampedModel):
    """Roadmap timeline entry."""
    year = models.CharField(max_length=10)
    phase = models.CharField(max_length=30, blank=True)
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.year} {self.title}"


class LeadershipMember(TimeStampedModel):
    """Leadership card content."""
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120, blank=True)
    title = models.CharField(max_length=120, blank=True)
    bio = models.TextField(blank=True)
    avatar_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name


class NodeItem(TimeStampedModel):
    """Core node/system card."""
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=120, blank=True)
    description = models.TextField(blank=True)
    cta_label = models.CharField(max_length=80, blank=True)
    cta_url = models.CharField(max_length=255, blank=True)
    icon_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name


class ResearchLab(TimeStampedModel):
    """Research lab card content."""
    name = models.CharField(max_length=120)
    status = models.CharField(max_length=40, blank=True)
    category = models.CharField(max_length=120, blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name


class FeedItem(TimeStampedModel):
    """News/feed item for transmissions list."""
    date = models.DateField()
    category = models.CharField(max_length=60, blank=True)
    title = models.CharField(max_length=160)
    summary = models.TextField(blank=True)
    cta_label = models.CharField(max_length=80, blank=True)
    cta_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-date", "order", "id"]

    def __str__(self) -> str:
        return self.title


class LedgerMetric(TimeStampedModel):
    """Investor ledger metric tile."""
    label = models.CharField(max_length=80)
    value = models.CharField(max_length=80)
    trend_label = models.CharField(max_length=40, blank=True)
    trend_value = models.CharField(max_length=40, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label


class Filing(TimeStampedModel):
    """SEC filing entry."""
    code = models.CharField(max_length=20)
    title = models.CharField(max_length=160)
    date = models.DateField()
    url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-date", "order", "id"]

    def __str__(self) -> str:
        return f"{self.code} {self.title}"


class ContactChannel(TimeStampedModel):
    """Contact/IR channel details."""
    label = models.CharField(max_length=120)
    value = models.CharField(max_length=160)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.label


class JobBenefit(TimeStampedModel):
    """Careers benefit card."""
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    icon_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.title


class JobPosition(TimeStampedModel):
    """Open job position row."""
    title = models.CharField(max_length=160)
    org = models.CharField(max_length=120, blank=True)
    department = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    node = models.CharField(max_length=120, blank=True)
    employment_type = models.CharField(max_length=60, blank=True)
    url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.title


class JobApplication(TimeStampedModel):
    """Job application / resume submission for Join Us section. All fields mandatory."""

    job = models.ForeignKey(
        JobPosition,
        on_delete=models.CASCADE,
        related_name="applications",
        help_text="Job position applied for",
    )
    name = models.CharField(max_length=160)
    email = models.EmailField()
    subject_protocol = models.CharField(max_length=255)
    transmission_content = models.TextField()
    resume = models.FileField(upload_to="resumes/%Y/%m/")

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} - {self.job.title}"


class Policy(TimeStampedModel):
    """Policy/legal block content."""
    title = models.CharField(max_length=120)
    body = models.TextField(blank=True)
    icon = models.CharField(max_length=120, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.title


class Transmission(TimeStampedModel):
    """Terminal form submission - name, email, subject_protocol, transmission_content."""

    name = models.CharField(max_length=160)
    email = models.EmailField()
    subject_protocol = models.CharField(max_length=255)
    transmission_content = models.TextField()

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.name} - {self.subject_protocol}"


class TerminalPrompt(TimeStampedModel):
    """Terminal mockup copy and placeholders. 4 main fields: label, value, description, icon_url."""
    label = models.CharField(max_length=120, blank=True)
    value = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    icon_url = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["id"]

    def __str__(self) -> str:
        return self.label or "Terminal"


class ContentBlock(TimeStampedModel):
    """Generic JSON content payload for custom sections."""
    key = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    data = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.key
