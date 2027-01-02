"""URL configuration for the demo project."""

from django.conf import settings
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("__reload__/", include("django_browser_reload.urls")),
]

# DEBUG only: the gallery serves component source, so it is never a public
# route. The demo serves the gallery and nothing else, so the root URL, which
# hands the visitor to the gallery's index, is routed only alongside it.
if settings.DEBUG:
    urlpatterns += [
        path(
            "",
            RedirectView.as_view(pattern_name="django_cotton_gallery:index"),
            name="home",
        ),
        path("", include("django_cotton_gallery.urls")),
    ]
