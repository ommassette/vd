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
        ('Translations — FR', {
            'fields': (
                'hero_prefix_fr', 'intro_text_fr', 'brand_name_fr',
                'about_lead_fr', 'about_body_fr', 'industries_lead_fr',
                'dark_section_text_fr', 'dark_section_title_fr',
            ),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': (
                'hero_prefix_de', 'intro_text_de', 'brand_name_de',
                'about_lead_de', 'about_body_de', 'industries_lead_de',
                'dark_section_text_de', 'dark_section_title_de',
            ),
            'classes': ('collapse',),
        }),
    )


@admin.register(HeroWord, site=admin_site)
class HeroWordAdmin(admin.ModelAdmin):
    list_display = ('text', 'text_fr', 'text_de', 'css_class', 'order')
    list_editable = ('order',)
    fields = ('text', 'text_fr', 'text_de', 'css_class', 'order')


@admin.register(IndustryItem, site=admin_site)
class IndustryItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_fr', 'name_de', 'order')
    list_editable = ('order',)
    fields = ('name', 'name_fr', 'name_de', 'order')


@admin.register(Testimonial, site=admin_site)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author', 'position', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Testimonial', {
            'fields': ('quote', 'author', 'position', 'order')
        }),
        ('Translations — FR', {
            'fields': ('quote_fr', 'author_fr', 'position_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('quote_de', 'author_de', 'position_de'),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': ('intro_subtitle_fr', 'header_text_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('intro_subtitle_de', 'header_text_de'),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': (
                'title_fr', 'description_fr',
                'basic_name_fr', 'basic_price_fr', 'basic_price_kes_fr', 'basic_features_fr',
                'standard_name_fr', 'standard_price_fr', 'standard_price_kes_fr', 'standard_features_fr',
                'premium_name_fr', 'premium_price_fr', 'premium_price_kes_fr', 'premium_features_fr',
            ),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': (
                'title_de', 'description_de',
                'basic_name_de', 'basic_price_de', 'basic_price_kes_de', 'basic_features_de',
                'standard_name_de', 'standard_price_de', 'standard_price_kes_de', 'standard_features_de',
                'premium_name_de', 'premium_price_de', 'premium_price_kes_de', 'premium_features_de',
            ),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': ('brand_name_fr', 'copyright_text_fr', 'address_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('brand_name_de', 'copyright_text_de', 'address_de'),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': ('intro_subtitle_fr',),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('intro_subtitle_de',),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': ('title_fr', 'description_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('title_de', 'description_de'),
            'classes': ('collapse',),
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
        ('Translations — FR', {
            'fields': ('contact_text_fr', 'feedback_title_fr', 'feedback_text_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('contact_text_de', 'feedback_title_de', 'feedback_text_de'),
            'classes': ('collapse',),
        }),
    )


@admin.register(ContactMessage, site=admin_site)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('service', 'email', 'phone', 'created_at')
    readonly_fields = ('service', 'email', 'phone', 'created_at')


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
        ('Translations — FR', {
            'fields': (
                'title_fr', 'author_fr',
                'intro_paragraph_fr', 'paragraph_2_fr', 'subheading_1_fr',
                'paragraph_3_fr', 'paragraph_4_fr',
                'quote_text_fr', 'quote_author_fr',
                'mid_image_caption_fr',
                'subheading_2_fr', 'paragraph_5_fr', 'paragraph_6_fr', 'paragraph_7_fr',
            ),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': (
                'title_de', 'author_de',
                'intro_paragraph_de', 'paragraph_2_de', 'subheading_1_de',
                'paragraph_3_de', 'paragraph_4_de',
                'quote_text_de', 'quote_author_de',
                'mid_image_caption_de',
                'subheading_2_de', 'paragraph_5_de', 'paragraph_6_de', 'paragraph_7_de',
            ),
            'classes': ('collapse',),
        }),
    )


@admin.register(ArticlePageContent, site=admin_site)
class ArticlePageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Articles Page', {
            'fields': ('title', 'intro_text')
        }),
        ('Translations — FR', {
            'fields': ('title_fr', 'intro_text_fr'),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': ('title_de', 'intro_text_de'),
            'classes': ('collapse',),
        }),
    )


# =============================================================================
# CASE STUDY
# =============================================================================

class ScopeTagInline(admin.TabularInline):
    model = ScopeTag
    extra = 1
    fields = ('order', 'name', 'name_fr', 'name_de')
    ordering = ('order',)


class ColorSwatchInline(admin.TabularInline):
    model = ColorSwatch
    extra = 1
    fields = ('order', 'name', 'name_fr', 'name_de', 'hex_code')
    ordering = ('order',)


class TypefaceInline(admin.TabularInline):
    model = Typeface
    extra = 1
    fields = ('order', 'label', 'label_fr', 'label_de', 'display_name', 'font_family', 'google_fonts_url')
    ordering = ('order',)


class UIComponentInline(admin.TabularInline):
    model = UIComponent
    extra = 1
    fields = ('order', 'component_type', 'label', 'label_fr', 'label_de', 'content', 'content_fr', 'content_de')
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
        ('Translations — FR', {
            'fields': (
                'kicker_fr', 'client_name_fr', 'client_location_fr', 'scope_summary_fr',
                'brief_heading_fr', 'brief_body_fr',
                'direction_heading_fr', 'direction_body_fr',
                'craft_heading_fr', 'craft_body_fr',
                'transformation_heading_fr',
                'transformation_before_label_fr', 'transformation_after_label_fr',
                'design_system_heading_fr',
                'video_label_fr',
                'cta_heading_fr', 'cta_text_fr', 'cta_button_label_fr',
            ),
            'classes': ('collapse',),
        }),
        ('Translations — DE', {
            'fields': (
                'kicker_de', 'client_name_de', 'client_location_de', 'scope_summary_de',
                'brief_heading_de', 'brief_body_de',
                'direction_heading_de', 'direction_body_de',
                'craft_heading_de', 'craft_body_de',
                'transformation_heading_de',
                'transformation_before_label_de', 'transformation_after_label_de',
                'design_system_heading_de',
                'video_label_de',
                'cta_heading_de', 'cta_text_de', 'cta_button_label_de',
            ),
            'classes': ('collapse',),
        }),
    )


# =============================================================================
# SERVICE DOCUMENTS (RAG)
# =============================================================================

@admin.register(ServiceDocument, site=admin_site)
class ServiceDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'file')
    fields = ('title', 'title_fr', 'title_de', 'file')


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