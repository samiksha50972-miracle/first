"""
URL configuration for forms4 project.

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
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contact/',contact,name="contact"),
    path('insert_topic/',insert_topic,name="insert_topic"),
    path('insert_webpage/',insert_webpage,name="insert_webpage"),
    path('insert_access/',insert_access,name="insert_access"),
    path('insert_topic_mf/',insert_topic_mf,name='insert_topic_mf'),
    path('insert_webpage_mf/',insert_webpage_mf,name="insert_webpage_mf"),
    path('insert_access_mf/',insert_access_mf,name="insert_access_mf"),
    path('ContactDetails/',ContactDetails,name="ContactDetails"),

]
