import json
import os
from handler import lambda_handler

def test_event_file(event_file, description):
    print(f"\n{'='*60}")
    print(f"Probando: {description}")
    print(f"Archivo: {event_file}")
    print('='*60)
    
    try:
        with open(event_file, 'r', encoding='utf-8') as f:
            event = json.load(f)
        
        print(f"Evento enviado: {json.dumps(event, indent=2)}")
        print("-" * 40)
        
        response = lambda_handler(event, None)
        
        print(f"Status Code: {response['statusCode']}")
        print("Response Body:")
        body = json.loads(response['body'])
        print(json.dumps(body, indent=2, ensure_ascii=True))
        
        return True
        
    except Exception as e:
        print(f"Error al probar {event_file}: {str(e)}")
        return False

def main():
    print("INICIANDO PRUEBAS DE EVENTOS LAMBDA")
    print("=" * 60)
    
    test_cases = [
        ("events/popular.json", "Películas populares (página 1)"),
        ("events/popular-page2.json", "Películas populares (página 2)"),
        ("events/details-valid.json", "Detalles película válida (ID: 1)"),
        ("events/details-all-movies.json", "Detalles otra película (ID: 2)"),
        ("events/details-invalid.json", "Película inexistente (ID: 999) - Error 404"),
        ("events/invalid-endpoint.json", "Endpoint inválido - Error 400"),
        ("events/missing-endpoint.json", "Sin parámetro endpoint - Error 400"),
    ]
    
    successful_tests = 0
    total_tests = len(test_cases)
    
    for event_file, description in test_cases:
        if os.path.exists(event_file):
            if test_event_file(event_file, description):
                successful_tests += 1
        else:
            print(f"Archivo no encontrado: {event_file}")
    
    print(f"\n{'='*60}")
    print("RESUMEN DE PRUEBAS")
    print('='*60)
    print(f"Pruebas exitosas: {successful_tests}/{total_tests}")
    print(f"Pruebas fallidas: {total_tests - successful_tests}/{total_tests}")
    
    if successful_tests == total_tests:
        print("Todas las pruebas pasaron correctamente!")
    else:
        print("Algunas pruebas fallaron. Revisar los errores arriba.")
    
    print("=" * 60)

if __name__ == "__main__":
    main()