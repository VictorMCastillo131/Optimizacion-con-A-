"""
Tests para la API de asignación de ruedas
Ejecutar con: python manage.py test
"""

from django.test import TestCase
from rest_framework.test import APIClient
from .solver import obtener_solucion, PRECIOS, EMPRESAS, TIPOS


class SolverTestCase(TestCase):
    """Test del algortimo A*"""
    
    def test_solver_returns_valid_solution(self):
        """Verifica que el solver devuelva una solución válida"""
        resultado = obtener_solucion()
        
        self.assertEqual(resultado['status'], 'success')
        self.assertEqual(len(resultado['soluciones']), 4)
        self.assertGreater(resultado['costo_total'], 0)
    
    def test_solver_solution_assigns_all_types(self):
        """Verifica que se asignen todos los tipos de ruedas"""
        resultado = obtener_solucion()
        tipos_asignados = {sol['tipo'] for sol in resultado['soluciones']}
        
        self.assertEqual(tipos_asignados, set(TIPOS))


class APITestCase(TestCase):
    """Tests de los endpoints de API"""
    
    def setUp(self):
        self.client = APIClient()
    
    def test_solve_endpoint(self):
        """Test del endpoint /api/solve/"""
        response = self.client.get('/api/solve/')
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')
        self.assertIn('costo_total', data)
        self.assertIn('soluciones', data)
    
    def test_matrix_endpoint(self):
        """Test del endpoint /api/matrix/"""
        response = self.client.get('/api/matrix/')
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('empresas', data)
        self.assertIn('tipos', data)
        self.assertIn('precios', data)
        self.assertEqual(len(data['empresas']), 4)
        self.assertEqual(len(data['tipos']), 4)
    
    def test_health_endpoint(self):
        """Test del endpoint /api/health/"""
        response = self.client.get('/api/health/')
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'ok')
    
    def test_root_returns_html(self):
        """Test que la raíz devuelve HTML"""
        response = self.client.get('/')
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('text/html', response['Content-Type'])
