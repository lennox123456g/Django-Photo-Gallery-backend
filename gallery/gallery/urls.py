"""
URL configuration for gallery project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.conf import settings
from django.contrib import admin
from django.urls import path
from django.views import landing_page, ItemListView, ItemDetailView, PhotoDetailView
from django.views import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', landing_page, name='landing_page'),  # Landing page URL
    path('items/', ItemListView.as_view(), name='item_list'),  # Listing page URL
    path('items/<int:pk>/', ItemDetailView.as_view(), name='item_detail'),  # Item detail page URL
    path('photos/<int:pk>/', PhotoDetailView.as_view(), name='photo_detail'),  # Photo detail page URL

] 
# Serve media files in development (only if DEBUG is True)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
