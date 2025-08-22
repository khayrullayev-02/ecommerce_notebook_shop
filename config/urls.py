# """
# URL configuration for config project.
#
# The `urlpatterns` list routes URLs to views. For more information please see:
#     https://docs.djangoproject.com/en/4.2/topics/http/urls/
# Examples:
# Function views
#     1. Add an import:  from my_app import views
#     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# Class-based views
#     1. Add an import:  from other_app.views import Home
#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# Including another URLconf
#     1. Import the include() function: from django.urls import include, path
#     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# """
#
# from django.contrib import admin
# from django.shortcuts import redirect
# from django.urls import path, re_path, include
# #####
# from django.contrib.auth import views as auth_view
# from django.conf import settings
# from django.conf.urls.static import static
# from products import views as product_views
# #####
# from drf_yasg import openapi
# from drf_yasg.generators import OpenAPISchemaGenerator
# from drf_yasg.views import get_schema_view
# from rest_framework import permissions
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
#     TokenVerifyView
# )
# # from billing.views import CreateChargeView
#
#
#
#
# class JWTSchemaGenerator(OpenAPISchemaGenerator):
#     def get_security_definitions(self):
#         security_definitions = super().get_security_definitions()
#         security_definitions['Bearer'] = {
#             'type': 'apiKey',
#             'name': 'Authorization',
#             'in': 'header'
#         }
#         return security_definitions
#
#
# schema_view = get_schema_view(
#     openapi.Info(
#         title="API",
#         default_version='v1',
#         description="E-commerce API",
#         terms_of_service="https://www.google.com/policies/terms/",
#         contact=openapi.Contact(email="contact@myapi.local"),
#         license=openapi.License(name="BSD License"),
#     ),
#     public=True,
#     permission_classes=[permissions.AllowAny],
#     generator_class=JWTSchemaGenerator,
# )
#
#
# ########################
# def home_redirect(request):
#     return redirect('login')
# #########################
#
# # Ayhtnetifikatsiya chiqarish uchun
# from django.contrib.auth import views as auth_views
#
# urlpatterns = [
#     # Bosh sahifa login sahifasiga yo'naltiriladi
#     path('', home_redirect),
#
#     # tokenlar uchun
#     path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
#     path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
#
#     ########
#     # (ixtiyoriy) Djoser auth endpointlari, Djoserni JWT bn ishlatmoqchiman
#     path('auth/', include('djoser.urls')),
#     path('auth/', include('djoser.urls.jwt')),  # agar Djoser bilan JWT ishlatmoqchi bo'lsangiz
#
#     # login page
#     path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
#     path('logout/', auth_views.LogoutView.as_view(), name='logout'),
#
#     # categories.page
#     path('categories/', product_views.category_list_view, name='categories'),
#
# #   products
#     path('categories/<int:category_id>/', product_views.product_list_by_category, name='products-by-category'),
#
#     path('admin/', admin.site.urls),
#     path('api-auth/', include('rest_framework.urls')),  # DRF login/logout
#
#     path('api/v1/', include('products.urls')),
#     path('api/v1/sms-auth/', include('custom_auth.urls')),
#
#     path('api/v1/custom_auth/', include('djoser.urls')),
#     path('api/v1/custom_auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/v1/custom_auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
#     path('api/v1/custom_auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
#     # path('api/v1/pay/', CreateChargeView.as_view(), name='create-charge'),
#
#     re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
#     path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
#     path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
# ]
#
#
# from django.conf import settings
# from django.conf.urls.static import static
#
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
#
# ######################
# from django.conf import settings
# from django.conf.urls.static import static
#
# if settings.DEBUG:
#     from django.conf.urls.static import static
#     from django.conf import settings
#     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
#     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
#
# # ###########################


from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path, re_path, include
from django.conf import settings
from django.conf.urls.static import static
from products import views as product_views
from django.contrib.auth import views as auth_views

from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from drf_yasg.generators import OpenAPISchemaGenerator
from rest_framework import permissions
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)


# ---- Swagger uchun JWT support
class JWTSchemaGenerator(OpenAPISchemaGenerator):
    def get_security_definitions(self):
        security_definitions = super().get_security_definitions()
        security_definitions['Bearer'] = {
            'type': 'apiKey',
            'name': 'Authorization',
            'in': 'header'
        }
        return security_definitions


schema_view = get_schema_view(
    openapi.Info(
        title="E-commerce API",
        default_version='v1',
        description="E-commerce API with JWT auth",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="contact@myapi.local"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
    generator_class=JWTSchemaGenerator,
)


# ---- Bosh sahifa login sahifasiga yo'naltirish
def home_redirect(request):
    return redirect('login')


urlpatterns = [
    # Bosh sahifa
    path('', home_redirect),

    # JWT token endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    # Djoser auth endpointlari (optional)
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),  # Djoser + JWT

    # Login / Logout (HTML)
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', auth_views.RegisterView.as_view(), name='register'),

    # Categories / Products
    path('categories/', product_views.category_list_view, name='categories'),
    path('categories/<int:category_id>/', product_views.product_list_by_category, name='products-by-category'),

    # Admin panel
    path('admin/', admin.site.urls),

    # DRF browsable API login/logout
    path('api-auth/', include('rest_framework.urls')),

    # API v1 endpoints
    path('api/v1/', include('products.urls')),
    path('api/v1/sms-auth/', include('custom_auth.urls')),

    # Custom auth JWT
    path('api/v1/custom_auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/custom_auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/v1/custom_auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    # Swagger / Redoc
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]


# Static va media fayllar
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

