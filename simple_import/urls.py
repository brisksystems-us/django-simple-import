try:
    from django.urls import re_path
except ImportError:  # pragma: no cover - older Django fallback
    from django.conf.urls import url as re_path
from simple_import import views

urlpatterns = [
    re_path(r'^start_import/$', views.start_import, name='simple_import-start_import'),
    re_path(r'^match_columns/(?P<import_log_id>\d+)/$', views.match_columns, name='simple_import-match_columns'),
    re_path(r'^match_relations/(?P<import_log_id>\d+)/$', views.match_relations, name='simple_import-match_relations'),
    re_path(r'^do_import/(?P<import_log_id>\d+)/$', views.do_import, name='simple_import-do_import'),
]
