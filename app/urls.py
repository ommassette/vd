from django.urls import path, re_path, register_converter
from . import views


class LangConverter:
    regex = 'en|fr|de'
    def to_python(self, value):
        return value
    def to_url(self, value):
        return value


register_converter(LangConverter, 'lang')


urlpatterns = [
    # Root — detects browser language and redirects
    path('', views.root_redirect, name='root'),

    # Non-language-specific paths (must come before catch-all)
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('api/chatbot/', views.chatbot_query_view, name='chatbot_query'),
    path('consent/log/', views.log_consent, name='log_consent'),

    # Language-prefixed pages
    path('<lang:lang>/', views.index, name='index'),
    path('<lang:lang>/services/', views.services, name='services'),
    path('<lang:lang>/portfolio/', views.portfolio, name='portfolio'),
    path('<lang:lang>/portfolio/<int:project_id>/case-study/', views.case_study_detail, name='case_study_detail'),
    path('<lang:lang>/contact/', views.contact, name='contact'),
    path('<lang:lang>/privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('<lang:lang>/terms/', views.terms, name='terms'),
    path('<lang:lang>/articles/', views.articles, name='articles'),
    path('<lang:lang>/articles/<slug:slug>/', views.article_detail, name='article_detail'),
    path('<lang:lang>/impressum/', views.impressum, name='impressum'),

    # Catch-all legacy redirect — must be last
    re_path(r'^(?P<rest>.*)$', views.legacy_redirect, name='legacy_redirect'),
]