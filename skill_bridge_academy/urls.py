"""
URL configuration for skill_bridge_academy project.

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
from homeapp import views
from rest_framework_simplejwt.views import ( TokenObtainPairView,TokenRefreshView,)


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('courses/', views.courses, name='courses'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('enroll/<int:course_id>/', views.enroll, name='enroll'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('api/courses/', views.api_courses, name='api_courses'),
    path('api/courses/<int:id>/', views.api_course_detail, name='api_course_detail'),
    path('api/register/', views.api_register, name='api_register'),
    path('api/login/', views.api_login, name='api_login'),
    path('api/profile/<int:id>/', views.api_profile, name='api_profile'),
    path('api/enroll/', views.api_enroll, name='api_enroll'),
    path('api/mycourses/<int:student_id>/',views.api_my_courses,name='api_my_courses'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/progress/<int:enrollment_id>/',views.api_update_progress,name='api_update_progress'),
]
