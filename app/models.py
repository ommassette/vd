# app/models.py
import hashlib
import logging

from cloudinary.models import CloudinaryField
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver
from django.utils import timezone

from .rag_engine import delete_document_from_vector_db, process_and_ingest_document

logger = logging.getLogger(__name__)


class HomePageContent(models.Model):
    hero_prefix = models.CharField(
        max_length=255, blank=True, null=True, default="We help businesses with"
    )
    intro_text = models.TextField(
        blank=True, null=True, default="Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua"
    )
    intro_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )
    brand_name = models.CharField(max_length=255, blank=True, null=True, default="Valgus Designs")
    about_lead = models.TextField(
        blank=True, null=True, default="Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    )
    about_body = models.TextField(
        blank=True, null=True, default="Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
    )
    about_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )
    industries_lead = models.TextField(
        blank=True, null=True, default="Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt."
    )
    dark_section_text = models.TextField(
        blank=True, null=True, default="Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore."
    )
    dark_section_title = models.CharField(
        max_length=255, blank=True, null=True, default="Bold ideas built to last"
    )
    dark_section_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )

    class Meta:
        verbose_name = "Home Page Content"
        verbose_name_plural = "Home Page Content"

    def __str__(self):
        return "Home Page Content Configuration"


class HeroWord(models.Model):
    text = models.CharField(max_length=100, blank=True, null=True)
    css_class = models.CharField(
        max_length=100, blank=True, null=True, help_text="e.g. word--content, word--web, word--design"
    )
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.text or "Hero Word"


class IndustryItem(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name or "Industry Item"


class Testimonial(models.Model):
    quote = models.TextField(blank=True, null=True)
    author = models.CharField(max_length=255, blank=True, null=True)
    position = models.CharField(max_length=255, blank=True, null=True)
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.author or 'Unknown'} - {self.position or 'Unknown'}"


class ServicesPageContent(models.Model):
    intro_subtitle = models.CharField(
        max_length=255, blank=True, null=True, default="Lorem ipsum dolor sit ut labore"
    )
    header_text = models.TextField(
        blank=True, null=True, default="Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat."
    )
    header_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )

    class Meta:
        verbose_name = "Services Page Content"
        verbose_name_plural = "Services Page Content"

    def __str__(self):
        return "Services Page Configuration"


class ServiceItem(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    basic_name = models.CharField(max_length=100, blank=True, null=True, default="Basic")
    basic_price = models.CharField(
        max_length=50, blank=True, null=True, default="€500",
        help_text="Price in EUR. Include the symbol — e.g. '€500' or '€1,200'."
    )
    basic_price_kes = models.CharField(
        max_length=50, blank=True, null=True,
        help_text="Price in KES. Include 'KES' prefix — e.g. 'KES 75,000'."
    )
    basic_features = models.TextField(blank=True, null=True, help_text="Put each feature on a new line")

    standard_name = models.CharField(max_length=100, blank=True, null=True, default="Standard")
    standard_price = models.CharField(
        max_length=50, blank=True, null=True, default="€1,200",
        help_text="Price in EUR. Include the symbol — e.g. '€1,200'."
    )
    standard_price_kes = models.CharField(
        max_length=50, blank=True, null=True,
        help_text="Price in KES. Include 'KES' prefix — e.g. 'KES 180,000'."
    )
    standard_features = models.TextField(blank=True, null=True, help_text="Put each feature on a new line")

    premium_name = models.CharField(max_length=100, blank=True, null=True, default="Premium")
    premium_price = models.CharField(
        max_length=50, blank=True, null=True, default="€2,500",
        help_text="Price in EUR. Include the symbol — e.g. '€2,500'."
    )
    premium_price_kes = models.CharField(
        max_length=50, blank=True, null=True,
        help_text="Price in KES. Include 'KES' prefix — e.g. 'KES 375,000'."
    )
    premium_features = models.TextField(blank=True, null=True, help_text="Put each feature on a new line")

    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title or "Service Item"

    def get_basic_features_list(self):
        if not self.basic_features:
            return []
        return [f.strip() for f in self.basic_features.split('\n') if f.strip()]

    def get_standard_features_list(self):
        if not self.standard_features:
            return []
        return [f.strip() for f in self.standard_features.split('\n') if f.strip()]

    def get_premium_features_list(self):
        if not self.premium_features:
            return []
        return [f.strip() for f in self.premium_features.split('\n') if f.strip()]


class SiteSettings(models.Model):
    brand_name = models.CharField(max_length=255, blank=True, null=True, default="Valgus Designs")
    copyright_text = models.CharField(max_length=255, blank=True, null=True, default="© 2026 Valgus Designs. All rights reserved.")
    address = models.CharField(max_length=255, blank=True, null=True, default="123 Lorem Street, Dolor City")
    email = models.EmailField(blank=True, null=True, default="hello@valgusdesigns.com")
    phone = models.CharField(max_length=50, blank=True, null=True, default="+1 234 567 890")
    whatsapp_url = models.URLField(max_length=500, blank=True, null=True, default="#")
    privacy_policy_url = models.URLField(max_length=500, blank=True, null=True, default="#")
    terms_url = models.URLField(max_length=500, blank=True, null=True, default="#")

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Global Site Footer Settings"


class PortfolioPageContent(models.Model):
    intro_subtitle = models.CharField(
        max_length=255, blank=True, null=True, default="Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore"
    )

    class Meta:
        verbose_name = "Portfolio Page Content"
        verbose_name_plural = "Portfolio Page Content"

    def __str__(self):
        return "Portfolio Page Configuration"


class Project(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    project_url = models.URLField(max_length=500, blank=True, null=True, default="#")
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title or "Project"


class ContactPageContent(models.Model):
    contact_text = models.TextField(blank=True, null=True, default="Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua")
    feedback_title = models.CharField(max_length=255, blank=True, null=True, default="Feedback")
    feedback_text = models.TextField(blank=True, null=True, default="Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore")

    class Meta:
        verbose_name = "Contact Page Content"
        verbose_name_plural = "Contact Page Content"

    def __str__(self):
        return "Contact Page Configuration"


class ContactMessage(models.Model):
    service = models.CharField(max_length=255, blank=True, null=True)
    timeline = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        contact = self.email or self.phone or "No Contact"
        return f"{self.service or 'General'} — {contact}"


class FeedbackMessage(models.Model):
    """
    DEPRECATED — no longer receives submissions from the public contact form.
    Retained to preserve existing feedback records.
    """
    position = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        return f"Feedback ({self.position or 'General'}) - {self.email or 'No Email'}"


class Article(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, help_text="Auto-fills from title — edit if needed for SEO")
    author = models.CharField(max_length=100, blank=True, null=True, default="Valgus Creative")
    published_at = models.DateTimeField(default=timezone.now)
    is_published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    hero_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )

    intro_paragraph = models.TextField(
        blank=True, null=True,
        help_text="Opening paragraph — gets the big magazine-style drop cap."
    )
    paragraph_2 = models.TextField(blank=True, null=True)
    subheading_1 = models.CharField(max_length=255, blank=True, null=True)
    paragraph_3 = models.TextField(blank=True, null=True)
    paragraph_4 = models.TextField(blank=True, null=True)

    quote_text = models.TextField(
        blank=True, null=True,
        help_text="Optional pull quote shown between the two content blocks."
    )
    quote_author = models.CharField(
        max_length=255, blank=True, null=True,
        help_text="Optional attribution for the quote."
    )

    mid_image = CloudinaryField(
        'image',
        blank=True, null=True,
        transformation={'fetch_format': 'auto', 'quality': 'auto'}
    )
    mid_image_caption = models.CharField(max_length=255, blank=True, null=True)

    subheading_2 = models.CharField(max_length=255, blank=True, null=True)
    paragraph_5 = models.TextField(blank=True, null=True)
    paragraph_6 = models.TextField(blank=True, null=True)
    paragraph_7 = models.TextField(
        blank=True, null=True,
        help_text="Closing paragraph. Leave blank if the article ends earlier."
    )

    class Meta:
        ordering = ['order', '-published_at']

    def __str__(self):
        return self.title or "Untitled Article"


class ArticlePageContent(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True, default="Articles")
    intro_text = models.TextField(
        blank=True, null=True,
        default="Notes on branding, design, and building businesses that look the part."
    )

    class Meta:
        verbose_name = "Article Page Content"
        verbose_name_plural = "Article Page Content"

    def __str__(self):
        return "Article Page Configuration"


class ServiceDocument(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='service_documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new and self.file:
            process_and_ingest_document(self.file.path)


@receiver(post_delete, sender=ServiceDocument)
def auto_delete_rag_vector(sender, instance, **kwargs):
    if instance.file:
        delete_document_from_vector_db(instance.file.path)


class ConsentLog(models.Model):
    consent_id = models.CharField(max_length=64, db_index=True)
    essential = models.BooleanField(default=True)
    fonts_and_media = models.BooleanField(default=False)
    action = models.CharField(max_length=32)
    page_path = models.CharField(max_length=255, blank=True, default="/")
    ip_hash = models.CharField(max_length=64, blank=True)
    user_agent_hash = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.consent_id[:8]} | media={self.fonts_and_media} | {self.action}"

    @staticmethod
    def hash_value(value):
        if not value:
            return ""
        return hashlib.sha256(value.encode("utf-8")).hexdigest()

class TeamPageContent(models.Model):
    intro_subtitle = models.CharField(
        max_length=255, blank=True, null=True, default="The people behind the work"
    )

    class Meta:
        verbose_name = "Team Page Content"
        verbose_name_plural = "Team Page Content"

    def __str__(self):
        return "Team Page Configuration"


class TeamMember(models.Model):
    name = models.CharField(max_length=255)
    url = models.URLField(max_length=500, blank=True, null=True, default="#")
    order = models.PositiveIntegerField(blank=True, null=True, default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name or "Team Member"