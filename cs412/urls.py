"""
URL configuration for cs412 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static  # Add for static files
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hw/', include('hw.urls')),
    path('quotes/', include('quotes.urls')), #Connecting quotes/urls.py to main urls.py for A1
    path('formdata/', include('formdata.urls')), # module2 ex.
    path('restaurant/', include('restaurant.urls')), # A2 
    path('blog/', include('blog.urls')),    # module3 ex.
    path('mini_insta/', include('mini_insta.urls')), # A3 
    path('marathon_analytics/', include('marathon_analytics.urls')),
    path('voter_analytics/', include('voter_analytics.urls')),
    path('dadjokes/', include('dadjokes.urls')),
    path('project/', include('project.urls')),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT) + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
