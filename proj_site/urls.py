"""
URL configuration for proj_site project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from os import name
from django.contrib import admin
from django.urls import path, include
from app_caddoc import views
from app_krssite import views as site_views
from app_krsportal import views as portal_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',site_views.inicio, name='inicio'),
    path('sobre/', site_views.sobre, name='sobre'),
    path('servicos/', site_views.servicos, name='servicos'),
    path('contatos/', site_views.contatos, name='contatos'),
    path('portifolio_download/', site_views.portifolio_download, name='portifolio_download'),
    path('login/', portal_views.login, name='login'),
    path('portal/', portal_views.portal, name='portal')
]
