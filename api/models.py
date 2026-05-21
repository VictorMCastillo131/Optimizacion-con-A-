"""
API Models - Actualmente no usamos modelos de base de datos,
pero aquí pueden agregarse si se necesita persistencia.
"""

from django.db import models


class Solution(models.Model):
    """Modelo para guardar soluciones (opcional)"""
    created_at = models.DateTimeField(auto_now_add=True)
    cost = models.IntegerField()
    solution_data = models.JSONField()

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Solution #{self.id} - Cost: ${self.cost}"
