from django.urls import path
from . import views

urlpatterns = [
    path(r'', views.IndexView.as_view()),
    path(r'page/(\d+)',views.IndexView.as_view()),
    path(r'post/(\d+)',views.DetialView.as_view()),
    path(r'category/(\d+)',views.getPostByCid),
    path(r'archive/(?P<year>\d+)/(?P<month>\d+)',views.getPostBycreated),
    path(r'archive/',views.getPostBycreated)
]