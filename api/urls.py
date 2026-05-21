from django.urls import path
from . import views

urlpatterns = [
    path('solve/', views.solve, name='solve'),
    path('matrix/', views.get_matrix, name='get_matrix'),
    path('health/', views.health, name='health'),
]
