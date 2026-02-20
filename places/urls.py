"""
URL configuration for trio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from places import views
from places.views import tours

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog_details/',views.blog_details,name='blog-details'),
    path('booking/',views.booking,name='booking'),
    path('contact/', views.contact,name='contact'),
    path('dastination_details/',views.destination_details,name='destination-details'),
    path('destinations/',views.destinations,name='destinations'),
    path('faq/',views.faq,name='faq'),
    path('gallery/',views.gallery,name='gallery'),
    path('index/', views.index,name='index'),
    path('privacy/',views.privacy,name='privacy'),
    path('terms/',views.terms,name='terms'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('tours/',views.tours,name='tours'),
    path('tour_details/',views.tour_details,name='tour-details'),
    path('starter_page/',views.starter_page,name='starter_page'),

]
