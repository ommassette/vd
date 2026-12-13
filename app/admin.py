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
    ConsentLog,
    ContactMessage,
    ContactPageContent,
    FeedbackMessage,
    HeroWord,
    HomePageContent,
    IndustryItem,
    PortfolioPageContent,
    Project,
    ServiceDocument,
    ServiceItem,
    ServicesPageContent,
    SiteSettings,
    Testimonial,
    TeamPageContent,
    TeamMember,
)


@admin.register(HomePageContent, site=admin_site)
class HomePageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Hero', {'fields': ('hero_prefix',)}),
        ('Intro', {'fields': ('intro_text', 'intro_image')}),
        ('Brand', {'fields': ('brand_name',)}),
        ('About', {'fields': ('about_lead', 'about_body', 'about_image')}),
        ('Industries', {'fields': ('industries_lead',)}),
        ('Dark Section', {'fields': ('dark_section_text', 'dark_section_title', 'dark_section_image')}),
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
        ('Testimonial', {'fields': ('quote', 'author', 'position', 'order')}),
    )


@admin.register(ServicesPageContent, site=admin_site)
class ServicesPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Page Header', {'fields': ('intro_subtitle', 'header_text', 'header_image')}),
    )


@admin.register(ServiceItem, site=admin_site)
class ServiceItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'basic_price', 'basic_price_kes', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Service', {'fields': ('title', 'description', 'order')}),
        ('Basic Tier', {'fields': ('basic_name', 'basic_price', 'basic_price_kes', 'basic_features')}),
        ('Standard Tier', {'fields': ('standard_name', 'standard_price', 'standard_price_kes', 'standard_features')}),
        ('Premium Tier', {'fields': ('premium_name', 'premium_price', 'premium_price_kes', 'premium_features')}),
    )


@admin.register(SiteSettings, site=admin_site)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Brand & Footer', {'fields': ('brand_name', 'copyright_text', 'address')}),
        ('Contact', {'fields': ('email', 'phone', 'whatsapp_url')}),
        ('Legal Links', {'fields': ('privacy_policy_url', 'terms_url')}),
    )


@admin.register(PortfolioPageContent, site=admin_site)
class PortfolioPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Page Header', {'fields': ('intro_subtitle',)}),
    )


@admin.register(Project, site=admin_site)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)
    fieldsets = (
        ('Project', {'fields': ('title', 'project_url', 'order')}),
    )


@admin.register(ContactPageContent, site=admin_site)
class ContactPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Contact Page', {'fields': ('contact_text', 'feedback_title', 'feedback_text')}),
    )


@admin.register(ContactMessage, site=admin_site)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('service', 'timeline', 'email', 'phone', 'created_at')
    readonly_fields = ('service', 'timeline', 'email', 'phone', 'created_at')


@admin.register(FeedbackMessage, site=admin_site)
class FeedbackMessageAdmin(admin.ModelAdmin):
    list_display = ('position', 'email', 'created_at')
    readonly_fields = ('position', 'feedback', 'email', 'created_at')


@admin.register(Article, site=admin_site)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_at', 'is_published', 'order')
    list_editable = ('is_published', 'order')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Article Meta', {'fields': ('title', 'slug', 'author', 'published_at', 'is_published', 'order')}),
        ('Hero Image', {'fields': ('hero_image',)}),
        ('Content — Block 1', {
            'fields': ('intro_paragraph', 'paragraph_2', 'subheading_1', 'paragraph_3', 'paragraph_4'),
            'description': 'The intro paragraph gets the drop cap. Any field left blank is skipped.',
        }),
        ('Pull Quote (Optional)', {
            'fields': ('quote_text', 'quote_author'),
            'description': 'Leave blank to skip — nothing renders if both fields are empty.',
        }),
        ('Mid Article Image', {'fields': ('mid_image', 'mid_image_caption')}),
        ('Content — Block 2', {'fields': ('subheading_2', 'paragraph_5', 'paragraph_6', 'paragraph_7')}),
    )


@admin.register(ArticlePageContent, site=admin_site)
class ArticlePageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Articles Page', {'fields': ('title', 'intro_text')}),
    )


@admin.register(ServiceDocument, site=admin_site)
class ServiceDocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at', 'file')
    readonly_fields = ('uploaded_at',)
    fields = ('title', 'file', 'uploaded_at')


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
    
@admin.register(TeamPageContent, site=admin_site)
class TeamPageContentAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Page Header', {'fields': ('intro_subtitle',)}),
    )


@admin.register(TeamMember, site=admin_site)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)
    fields = ('name', 'url', 'order')