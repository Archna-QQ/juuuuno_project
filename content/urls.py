"""URL routes for public content APIs."""

from django.urls import path

from content import views


urlpatterns = [
    path("site/", views.site_payload, name="site-payload"),
    path("settings/", views.site_settings, name="site-settings"),
    path("nav/", views.nav_items, name="nav-items"),
    path("footer/", views.footer_links, name="footer-links"),
    path("hero/", views.hero_section, name="hero-section"),
    path("stats/", views.stats, name="stats"),
    path("roadmap/", views.roadmap, name="roadmap"),
    path("leadership/", views.leadership, name="leadership"),
    path("nodes/", views.nodes, name="nodes"),
    path("research-labs/", views.research_labs, name="research-labs"),
    path("feed/", views.feed, name="feed"),
    path("ledger/metrics/", views.ledger_metrics, name="ledger-metrics"),
    path("ledger/filings/", views.filings, name="ledger-filings"),
    path("contact/", views.contact_channels, name="contact-channels"),
    path("jobs/benefits/", views.job_benefits, name="job-benefits"),
    path("jobs/positions/", views.job_positions, name="job-positions"),
    path("jobs/apply/", views.job_application, name="job-application"),
    path("policies/", views.policies, name="policies"),
    path("terminal/", views.terminal, name="terminal"),
    path("terminal/send/", views.terminal_transmission, name="terminal-transmission"),
    path("content/<str:key>/", views.content_block, name="content-block"),
]
