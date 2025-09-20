from django.urls import path
from . import views

urlpatterns = [
    # /logs/ というURLへのアクセスは、views.pyのindex関数が担当する
    path('', views.index, name='index'),
    path('add/', views.add_log, name='add_log'),
    path('log/<int:log_id>/edit/', views.edit_log, name='edit_log'),
    path('log/<int:log_id>/delete/', views.delete_log, name='delete_log'),
]