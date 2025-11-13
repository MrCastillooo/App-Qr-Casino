# docs_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # --- Rutas de Documentos (ya las tienes) ---
    path('', views.document_list, name='document_list'),
    path('doc/<int:pk>/', views.password_prompt, name='password_prompt'),
    path('doc/<int:pk>/qr/', views.generate_qr, name='generate_qr'),
    path('doc/<int:pk>/serve/', views.serve_pdf, name='serve_pdf'),

    # --- AÑADE ESTAS 4 NUEVAS RUTAS PARA POZOS ---
    path('pozos/', views.pozo_list, name='pozo_list'),
    path('pozos/nuevo/', views.pozo_create, name='pozo_create'),
    path('pozos/editar/<int:pk>/', views.pozo_update, name='pozo_update'),
    path('pozos/eliminar/<int:pk>/', views.pozo_delete, name='pozo_delete'),
]