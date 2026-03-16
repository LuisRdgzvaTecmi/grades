from django.urls import path
from . import views

urlpatterns = [
    # Subjects
    path('', views.subject_list, name='subject_list'),
    path('subject/new/', views.subject_create, name='subject_create'),
    path('subject/<int:pk>/', views.subject_detail, name='subject_detail'),
    path('subject/<int:pk>/edit/', views.subject_update, name='subject_update'),
    path('subject/<int:pk>/delete/', views.subject_delete, name='subject_delete'),
    # Activities
    path('subject/<int:subject_pk>/activity/new/', views.activity_create, name='activity_create'),
    path('activity/<int:pk>/edit/', views.activity_update, name='activity_update'),
    path('activity/<int:pk>/delete/', views.activity_delete, name='activity_delete'),
]
