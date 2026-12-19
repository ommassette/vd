# app/sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from app.models import Article


class StaticViewSitemap(Sitemap):
    protocol = "https"
    changefreq = "monthly"

    def items(self):
        return [
            "index",
            "services",
            "portfolio",
            "articles",
            "contact",
            "privacy_policy",
            "terms",
            "impressum",
        ]

    def location(self, item):
        return reverse(item)

    def priority(self, item):
        return {
            "index": 1.0,
            "services": 0.9,
            "portfolio": 0.9,
            "articles": 0.7,
            "contact": 0.7,
            "impressum": 0.4,
            "privacy_policy": 0.3,
            "terms": 0.3,
        }.get(item, 0.5)

    def lastmod(self, item):
        if item == "articles":
            latest = (
                Article.objects.filter(is_published=True)
                .order_by("-published_at")
                .first()
            )
            return latest.published_at if latest else None
        return None


class ArticleSitemap(Sitemap):
    protocol = "https"
    priority = 0.7
    changefreq = "weekly"

    def items(self):
        return Article.objects.filter(is_published=True).order_by("-published_at")

    def lastmod(self, obj):
        return obj.published_at

    def location(self, obj):
        return reverse("article_detail", kwargs={"slug": obj.slug})