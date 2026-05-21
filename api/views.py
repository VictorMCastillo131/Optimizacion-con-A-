from rest_framework.decorators import api_view
from rest_framework.response import Response
from .solver import obtener_solucion, PRECIOS, EMPRESAS, TIPOS

@api_view(['GET'])
def solve(request):
    """Resuelve el problema de asignación de ruedas usando A*"""
    try:
        resultado = obtener_solucion()
        return Response(resultado)
    except Exception as e:
        return Response({
            'status': 'error',
            'message': str(e)
        }, status=500)


@api_view(['GET'])
def get_matrix(request):
    """Devuelve la matriz de precios"""
    try:
        matriz = {
            'empresas': EMPRESAS,
            'tipos': TIPOS,
            'precios': PRECIOS
        }
        return Response(matriz)
    except Exception as e:
        return Response({
            'status': 'error',
            'message': str(e)
        }, status=500)


@api_view(['GET'])
def health(request):
    """Health check endpoint"""
    return Response({'status': 'ok', 'message': 'API is running'})
