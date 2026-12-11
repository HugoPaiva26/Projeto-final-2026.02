from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from produtos import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("admin/", admin.site.urls),

    path("produtos/", include("produtos.urls")),
    path("clientes/", include("clientes.urls")),
    path("pedidos/", include("pedidos.urls")),

    path("accounts/", include("django.contrib.auth.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)