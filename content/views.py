"""Public read-only API endpoints for dynamic site content."""

from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from content.models import (
    ContactChannel,
    ContentBlock,
    FeedItem,
    Filing,
    FooterLinkGroup,
    HeroSection,
    JobApplication,
    JobBenefit,
    JobPosition,
    LeadershipMember,
    LedgerMetric,
    NavItem,
    NodeItem,
    Policy,
    ResearchLab,
    RoadmapPhase,
    SiteSettings,
    StatItem,
    TerminalPrompt,
    Transmission,
)
from content.serializers import (
    ContactChannelSerializer,
    ContentBlockSerializer,
    FeedItemSerializer,
    FilingSerializer,
    FooterLinkGroupSerializer,
    HeroSectionSerializer,
    JobApplicationSerializer,
    JobBenefitSerializer,
    JobPositionSerializer,
    LeadershipMemberSerializer,
    LedgerMetricSerializer,
    NavItemSerializer,
    NodeItemSerializer,
    PolicySerializer,
    ResearchLabSerializer,
    RoadmapPhaseSerializer,
    SitePayloadSerializer,
    SiteSettingsSerializer,
    StatItemSerializer,
    TerminalPromptSerializer,
    TransmissionSerializer,
)


def _list(qs, fields):
    """Return a list of dicts for queryset fields."""
    return list(qs.values(*fields))


@extend_schema(responses=SiteSettingsSerializer)
@api_view(["GET"])
def site_settings(request):
    """Return global site settings."""
    settings = SiteSettings.objects.first()
    payload = {}
    if settings:
        payload = {
            "site_name": settings.site_name,
            "tagline": settings.tagline,
            "status": settings.status,
            "version": settings.version,
            "copyright_text": settings.copyright_text,
            "footer_note": settings.footer_note,
            "extra_fields": settings.extra_fields,
        }
    return Response(payload)


@extend_schema(responses=NavItemSerializer(many=True))
@api_view(["GET"])
def nav_items(request):
    """Return active navigation items."""
    data = _list(
        NavItem.objects.filter(is_active=True),
        ["id", "label", "url", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=FooterLinkGroupSerializer(many=True))
@api_view(["GET"])
def footer_links(request):
    """Return footer link groups with links."""
    groups = FooterLinkGroup.objects.all().prefetch_related("links")
    payload = []
    for group in groups:
        payload.append(
            {
                "id": group.id,
                "name": group.name,
                "order": group.order,
                "extra_fields": group.extra_fields,
                "links": _list(
                    group.links.all(),
                    ["id", "label", "url", "order", "extra_fields"],
                ),
            }
        )
    return Response(payload)


@extend_schema(responses=HeroSectionSerializer)
@api_view(["GET"])
def hero_section(request):
    """Return the active hero section."""
    hero = HeroSection.objects.filter(is_active=True).first()
    payload = {}
    if hero:
        payload = {
            "id": hero.id,
            "badge_text": hero.badge_text,
            "title": hero.title,
            "accent_title": hero.accent_title,
            "subtitle": hero.subtitle,
            "primary_cta_label": hero.primary_cta_label,
            "primary_cta_url": hero.primary_cta_url,
            "secondary_cta_label": hero.secondary_cta_label,
            "secondary_cta_url": hero.secondary_cta_url,
            "extra_fields": hero.extra_fields,
        }
    return Response(payload)


@extend_schema(responses=StatItemSerializer(many=True))
@api_view(["GET"])
def stats(request):
    """Return active KPI/stat items."""
    data = _list(
        StatItem.objects.filter(is_active=True),
        ["id", "label", "description", "icon_url", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=RoadmapPhaseSerializer(many=True))
@api_view(["GET"])
def roadmap(request):
    """Return active roadmap phases."""
    data = _list(
        RoadmapPhase.objects.filter(is_active=True),
        ["id", "year", "phase", "title", "description", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=LeadershipMemberSerializer(many=True))
@api_view(["GET"])
def leadership(request):
    """Return leadership cards."""
    data = _list(
        LeadershipMember.objects.filter(is_active=True),
        [
            "id",
            "name",
            "role",
            "title",
            "bio",
            "avatar_url",
            "order",
            "extra_fields",
        ],
    )
    return Response(data)


@extend_schema(responses=NodeItemSerializer(many=True))
@api_view(["GET"])
def nodes(request):
    """Return active node/system cards."""
    data = _list(
        NodeItem.objects.filter(is_active=True),
        [
            "id",
            "name",
            "category",
            "description",
            "cta_label",
            "cta_url",
            "icon_url",
            "order",
            "extra_fields",
        ],
    )
    return Response(data)


@extend_schema(responses=ResearchLabSerializer(many=True))
@api_view(["GET"])
def research_labs(request):
    """Return active research lab cards."""
    data = _list(
        ResearchLab.objects.filter(is_active=True),
        ["id", "name", "status", "category", "description", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=FeedItemSerializer(many=True))
@api_view(["GET"])
def feed(request):
    """Return active feed/transmission items."""
    data = _list(
        FeedItem.objects.filter(is_active=True),
        [
            "id",
            "date",
            "category",
            "title",
            "summary",
            "cta_label",
            "cta_url",
            "order",
            "extra_fields",
        ],
    )
    return Response(data)


@extend_schema(responses=LedgerMetricSerializer(many=True))
@api_view(["GET"])
def ledger_metrics(request):
    """Return active ledger metrics."""
    data = _list(
        LedgerMetric.objects.filter(is_active=True),
        [
            "id",
            "label",
            "value",
            "trend_label",
            "trend_value",
            "order",
            "extra_fields",
        ],
    )
    return Response(data)


@extend_schema(responses=FilingSerializer(many=True))
@api_view(["GET"])
def filings(request):
    """Return active SEC filings."""
    data = _list(
        Filing.objects.filter(is_active=True),
        ["id", "code", "title", "date", "url", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=ContactChannelSerializer(many=True))
@api_view(["GET"])
def contact_channels(request):
    """Return active contact channels."""
    data = _list(
        ContactChannel.objects.filter(is_active=True),
        ["id", "label", "value", "description", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=JobBenefitSerializer(many=True))
@api_view(["GET"])
def job_benefits(request):
    """Return active job benefits."""
    data = _list(
        JobBenefit.objects.filter(is_active=True),
        ["id", "title", "description", "icon_url", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=JobPositionSerializer(many=True))
@api_view(["GET"])
def job_positions(request):
    """Return active job positions."""
    data = _list(
        JobPosition.objects.filter(is_active=True),
        [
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
        ],
    )
    return Response(data)


@extend_schema(responses=PolicySerializer(many=True))
@api_view(["GET"])
def policies(request):
    """Return active policy blocks."""
    data = _list(
        Policy.objects.filter(is_active=True),
        ["id", "title", "body", "icon", "order", "extra_fields"],
    )
    return Response(data)


@extend_schema(responses=TerminalPromptSerializer(many=True))
@api_view(["GET"])
def terminal(request):
    """Return all active terminal prompt configs."""
    data = _list(
        TerminalPrompt.objects.filter(is_active=True),
        ["id", "label", "value", "description", "icon_url", "extra_fields"],
    )
    return Response(data)


@extend_schema(
    request=TransmissionSerializer,
    responses={201: TransmissionSerializer},
)
@api_view(["POST"])
def terminal_transmission(request):
    """Submit transmission from terminal form. Fields: name, email, subject_protocol, transmission_content, extra_fields."""
    serializer = TransmissionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=201)


@extend_schema(
    request=JobApplicationSerializer,
    responses={201: JobApplicationSerializer},
)
@api_view(["POST"])
def job_application(request):
    """Submit job application with resume (PDF only). All fields mandatory: job_id, name, email, subject_protocol, transmission_content, resume, extra_fields."""
    serializer = JobApplicationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=201)


@extend_schema(responses=ContentBlockSerializer)
@api_view(["GET"])
def content_block(request, key):
    """Return a single JSON content block by key."""
    block = get_object_or_404(ContentBlock, key=key, is_active=True)
    payload = {
        "id": block.id,
        "key": block.key,
        "description": block.description,
        "data": block.data,
        "updated_at": block.updated_at,
        "extra_fields": block.extra_fields,
    }
    return Response(payload)


@extend_schema(responses=SitePayloadSerializer)
@api_view(["GET"])
def site_payload(request):
    """Return a full site payload for single-request hydration."""
    settings = SiteSettings.objects.first()
    footer_groups = FooterLinkGroup.objects.all().prefetch_related("links")
    payload = {
        "settings": {
            "site_name": settings.site_name if settings else "",
            "tagline": settings.tagline if settings else "",
            "status": settings.status if settings else "",
            "version": settings.version if settings else "",
            "copyright_text": settings.copyright_text if settings else "",
            "footer_note": settings.footer_note if settings else "",
            "extra_fields": settings.extra_fields if settings else {},
        },
        "nav": _list(
            NavItem.objects.filter(is_active=True),
            ["id", "label", "url", "order", "extra_fields"],
        ),
        "footer_groups": [
            {
                "id": group.id,
                "name": group.name,
                "order": group.order,
                "extra_fields": group.extra_fields,
                "links": _list(
                    group.links.all(),
                    ["id", "label", "url", "order", "extra_fields"],
                ),
            }
            for group in footer_groups
        ],
        "hero": _list(
            HeroSection.objects.filter(is_active=True),
            [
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
            ],
        )[:1],
        "stats": _list(
            StatItem.objects.filter(is_active=True),
            ["id", "label", "description", "icon_url", "order", "extra_fields"],
        ),
        "roadmap": _list(
            RoadmapPhase.objects.filter(is_active=True),
            ["id", "year", "phase", "title", "description", "order", "extra_fields"],
        ),
        "leadership": _list(
            LeadershipMember.objects.filter(is_active=True),
            [
                "id",
                "name",
                "role",
                "title",
                "bio",
                "avatar_url",
                "order",
                "extra_fields",
            ],
        ),
        "nodes": _list(
            NodeItem.objects.filter(is_active=True),
            [
                "id",
                "name",
                "category",
                "description",
                "cta_label",
                "cta_url",
                "icon_url",
                "order",
                "extra_fields",
            ],
        ),
        "research_labs": _list(
            ResearchLab.objects.filter(is_active=True),
            ["id", "name", "status", "category", "description", "order", "extra_fields"],
        ),
        "feed": _list(
            FeedItem.objects.filter(is_active=True),
            [
                "id",
                "date",
                "category",
                "title",
                "summary",
                "cta_label",
                "cta_url",
                "order",
                "extra_fields",
            ],
        ),
        "ledger_metrics": _list(
            LedgerMetric.objects.filter(is_active=True),
            [
                "id",
                "label",
                "value",
                "trend_label",
                "trend_value",
                "order",
                "extra_fields",
            ],
        ),
        "filings": _list(
            Filing.objects.filter(is_active=True),
            ["id", "code", "title", "date", "url", "order", "extra_fields"],
        ),
        "contact_channels": _list(
            ContactChannel.objects.filter(is_active=True),
            ["id", "label", "value", "description", "order", "extra_fields"],
        ),
        "job_benefits": _list(
            JobBenefit.objects.filter(is_active=True),
            ["id", "title", "description", "icon_url", "order", "extra_fields"],
        ),
        "job_positions": _list(
            JobPosition.objects.filter(is_active=True),
            [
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
            ],
        ),
        "policies": _list(
            Policy.objects.filter(is_active=True),
            ["id", "title", "body", "icon", "order", "extra_fields"],
        ),
        "terminal": _list(
            TerminalPrompt.objects.filter(is_active=True),
            ["id", "label", "value", "description", "icon_url", "extra_fields"],
        )[:1],
    }
    return Response(payload)
