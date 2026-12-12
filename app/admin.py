```python
# app/admin.py
from django.conf import settings
from django.contrib import admin
from django.contrib.auth.models import Group, User

if getattr(settings, 'DEBUG', False):
    admin_site = admin.site
else:
    from django_otp.admin import OTPAdminSite
    from django_otp.plugins.otp_totp.models import TOTPDevice

    class ConditionalOTPAdmin(OTPAdminSite):
        pass

    admin_site = ConditionalOTPAdmin(name='OTPAdmin')

if not getattr(settings, 'DEBUG', False):
    admin_site.register(User)
    admin_site.register(Group)
    admin_site.register(TOTPDevice)

from .models import (
    Article,
    ArticlePageContent,
    CaseStudy,
    ColorSwatch,
    ConsentLog,
    ContactMessage,
    ContactPageContent,
    FeedbackMessage,
    HeroWord,
    HomePageContent,
    IndustryItem,
    PortfolioPageContent,
    Project,
    ProjectImage,
    ScopeTag,
    ServiceDocument,
    ServiceItem,
    ServicesPageContent,
    SiteSettings,
    Testimonial,
    Typeface,
    UIComponent,
)


# =============================================================================
# HOME PAGE
# =============================================================================

@admin.register(HomePageContent, site=admin_site)
class HomePageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Hero', {
            'fields': ('hero_prefix',)
        }),
        ('Intro', {
            'fields': ('intro_text', 'intro_image')
        }),
        ('Brand', {
            'fields': ('brand_name',)
        }),
        ('About', {
            'fields': ('about_lead', 'about_body', 'about_image')
        }),
        ('Industries', {
            'fields': ('industries_lead',)
        }),
        ('Dark Section', {
            'fields': ('dark_section_text', 'dark_section_title', 'dark_section_image')
        }),
    )


@admin.register(HeroWord, site=admin_site)
class HeroWordAdmin(admin.ModelAdmin):
    list_display = ('text', 'css_class', 'order')
    list_editable = ('order',)
    fields = ('text', 'css_class', 'order')


@admin.register(IndustryItem, site=admin_site)
class IndustryItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)
    fields = ('name', 'order')


@admin.register(Testimonial, site=admin_site)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author', 'position', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Testimonial', {
            'fields': ('quote', 'author', 'position', 'order')
        }),
    )


# =============================================================================
# SERVICES
# =============================================================================

@admin.register(ServicesPageContent, site=admin_site)
class ServicesPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Page Header', {
            'fields': ('intro_subtitle', 'header_text', 'header_image')
        }),
    )


@admin.register(ServiceItem, site=admin_site)
class ServiceItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'basic_price', 'basic_price_kes', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Service', {
            'fields': ('title', 'description', 'order'),
        }),
        ('Basic Tier', {
            'fields': ('basic_name', 'basic_price', 'basic_price_kes', 'basic_features'),
        }),
        ('Standard Tier', {
            'fields': ('standard_name', 'standard_price', 'standard_price_kes', 'standard_features'),
        }),
        ('Premium Tier', {
            'fields': ('premium_name', 'premium_price', 'premium_price_kes', 'premium_features'),
        }),
    )


# =============================================================================
# SITE SETTINGS
# =============================================================================

@admin.register(SiteSettings, site=admin_site)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Brand & Footer', {
            'fields': ('brand_name', 'copyright_text', 'address')
        }),
        ('Contact', {
            'fields': ('email', 'phone', 'whatsapp_url')
        }),
        ('Legal Links', {
            'fields': ('privacy_policy_url', 'terms_url')
        }),
    )


# =============================================================================
# PORTFOLIO
# =============================================================================

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


@admin.register(PortfolioPageContent, site=admin_site)
class PortfolioPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Page Header', {
            'fields': ('intro_subtitle',)
        }),
    )


@admin.register(Project, site=admin_site)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    inlines = [ProjectImageInline]
    fieldsets = (
        ('Project', {
            'fields': ('title', 'project_url', 'description', 'order')
        }),
    )


# =============================================================================
# CONTACT
# =============================================================================

@admin.register(ContactPageContent, site=admin_site)
class ContactPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Contact Page', {
            'fields': ('contact_text', 'feedback_title', 'feedback_text')
        }),
    )


@admin.register(ContactMessage, site=admin_site)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('service', 'timeline', 'email', 'phone', 'created_at')
    readonly_fields = ('service', 'timeline', 'email', 'phone', 'created_at')


@admin.register(FeedbackMessage, site=admin_site)
class FeedbackMessageAdmin(admin.ModelAdmin):
    list_display = ('position', 'email', 'created_at')
    readonly_fields = ('position', 'feedback', 'email', 'created_at')


# =============================================================================
# ARTICLES
# =============================================================================

@admin.register(Article, site=admin_site)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_at', 'is_published', 'order')
    list_editable = ('is_published', 'order')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Article Meta', {
            'fields': ('title', 'slug', 'author', 'published_at', 'is_published', 'order')
        }),
        ('Hero Image', {
            'fields': ('hero_image',)
        }),
        ('Content — Block 1', {
            'fields': ('intro_paragraph', 'paragraph_2', 'subheading_1', 'paragraph_3', 'paragraph_4'),
            'description': (
                'The intro paragraph gets the drop cap. '
                'Any field left blank is simply skipped in the layout.'
            )
        }),
        ('Pull Quote (Optional)', {
            'fields': ('quote_text', 'quote_author'),
            'description': 'Leave blank to skip — nothing renders if both fields are empty.'
        }),
        ('Mid Article Image', {
            'fields': ('mid_image', 'mid_image_caption')
        }),
        ('Content — Block 2', {
            'fields': ('subheading_2', 'paragraph_5', 'paragraph_6', 'paragraph_7')
        }),
    )


@admin.register(ArticlePageContent, site=admin_site)
class ArticlePageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Articles Page', {
            'fields': ('title', 'intro_text')
        }),
    )


# =============================================================================
# CASE STUDY
# =============================================================================

class ScopeTagInline(admin.TabularInline):
    model = ScopeTag
    extra = 1
    fields = ('order', 'name')
    ordering = ('order',)


class ColorSwatchInline(admin.TabularInline):
    model = ColorSwatch
    extra = 1
    fields = ('order', 'name', 'hex_code')
    ordering = ('order',)


class TypefaceInline(admin.TabularInline):
    model = Typeface
    extra = 1
    fields = ('order', 'label', 'display_name', 'font_family', 'google_fonts_url')
    ordering = ('order',)


class UIComponentInline(admin.TabularInline):
    model = UIComponent
    extra = 1
    fields = ('order', 'component_type', 'label', 'content')
    ordering = ('order',)


@admin.register(CaseStudy, site=admin_site)
class CaseStudyAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'client_name', 'year', 'show_transformation', 'show_design_system', 'show_video')
    list_filter = ('show_transformation', 'show_design_system', 'show_video')
    search_fields = ('project__title', 'client_name')
    readonly_fields = ('created_at',)
    inlines = [ScopeTagInline, ColorSwatchInline, TypefaceInline, UIComponentInline]

    fieldsets = (
        ('Linked Project', {
            'fields': ('project', 'created_at'),
        }),
        ('Hero & Meta', {
            'fields': ('kicker', 'client_name', 'client_location', 'year', 'scope_summary', 'hero_image'),
        }),
        ('01 — The Brief & Vision', {
            'fields': ('brief_heading', 'brief_body'),
        }),
        ('02 — The Creative Direction', {
            'fields': ('direction_heading', 'direction_body'),
        }),
        ('03 — The Craft & Execution', {
            'fields': ('craft_heading', 'craft_body'),
        }),
        ('04 — Transformation · Before & After (Optional)', {
            'fields': (
                'show_transformation', 'transformation_heading',
                'transformation_before_label', 'transformation_after_label',
                'transformation_before_image', 'transformation_after_image',
            ),
            'classes': ('wide',),
        }),
        ('05 — Design System (Optional)', {
            'fields': ('show_design_system', 'design_system_heading'),
            'classes': ('wide',),
        }),
        ('06 — Video Walkthrough (Optional)', {
            'fields': ('show_video', 'video_label', 'video_file', 'video_poster'),
        }),
        ('CTA (Optional Override)', {
            'fields': ('cta_heading', 'cta_text', 'cta_button_label'),
            'classes': ('collapse',),
        }),
    )


# =============================================================================
# SERVICE DOCUMENTS (RAG)
# =============================================================================

@admin.register(ServiceDocument, site=admin_site)
class ServiceDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'file')
    readonly_fields = ('uploaded_at',)
    fields = ('title', 'file', 'uploaded_at')


# =============================================================================
# CONSENT LOG
# =============================================================================

@admin.register(ConsentLog, site=admin_site)
class ConsentLogAdmin(admin.ModelAdmin):
    list_display = ('consent_id', 'action', 'fonts_and_media', 'page_path', 'created_at')
    list_filter = ('action', 'fonts_and_media', 'created_at')
    search_fields = ('consent_id', 'page_path', 'ip_hash')
    readonly_fields = (
        'consent_id', 'essential', 'fonts_and_media', 'action',
        'page_path', 'ip_hash', 'user_agent_hash', 'created_at',
    )
    ordering = ('-created_at',)

```

Removed all `*_fr` and `*_de` field references that are not defined in `models.py`, and aligned `ContactMessageAdmin` and `ServiceDocumentAdmin` with their model fields.