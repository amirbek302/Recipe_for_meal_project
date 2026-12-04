"""
URL configuration for Recipe_for_meal project.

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
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from recipes import views as recipes_views

from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/recipe/get/', recipes_views.RecipeListAPIView.as_view()),
    path('api/v1/recipe/get/<int:pk>/', recipes_views.RecipeDetailAPIView.as_view()),

    path('api/v2/recipe/post/', recipes_views.RecipeCreateAPIView.as_view()),
    path('api/v2/recipe/update/<int:pk>', recipes_views.RecipeUpdateAPIView.as_view()),
    path('api/v2/delete/<int:pk>', recipes_views.RecipeDeleteAPIView.as_view()),

    path('api/v4/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v4/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]



if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )