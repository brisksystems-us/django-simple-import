try:
    from django.urls import include, re_path
except ImportError:  # pragma: no cover - older Django fallback
    from django.conf.urls import include, url as re_path
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^simple_import/', include('simple_import.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
