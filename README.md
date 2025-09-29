# Lambda Subacol - Simulación de API TheMovieDB

Esta función AWS Lambda simula la API de TheMovieDB, devolviendo datos predefinidos en lugar de hacer llamadas reales a la API.

## Estructura del Proyecto

- `handler.py`: Código principal de la función Lambda.
- `mock_data.py`: Datos simulados para películas populares y detalles.
- `requirements.txt`: Dependencias (vacío, ya que usa solo librerías estándar de Python).

## Parámetros de Entrada

La función espera un evento JSON con los siguientes parámetros:

### Para películas populares:
```json
{
  "endpoint": "popular",
  "page": 1  // opcional, por defecto 1
}
```

### Para detalles de una película:
```json
{
  "endpoint": "details",
  "movieId": 1  // ID de la película (1-5 disponibles)
}
```

## Respuestas

### Películas Populares:
Devuelve un JSON similar a la respuesta real de `/movie/popular`:
```json
{
  "page": 1,
  "results": [
    {
      "id": 1,
      "title": "Inception",
      "overview": "...",
      // ... otros campos
    }
  ],
  "total_pages": 1,
  "total_results": 5
}
```

### Detalles de Película:
Devuelve un JSON con detalles extendidos de la película.

## Despliegue en AWS Lambda

1. **Empaquetar el código:**
   ```
   cd lambda-subacol
   zip -r lambda-subacol.zip .
   ```

2. **Crear la función Lambda en AWS:**
   - Ir a AWS Lambda Console.
   - Crear nueva función.
   - Runtime: Python 3.x.
   - Handler: `handler.lambda_handler`.
   - Subir el archivo ZIP.

3. **Configurar permisos:**
   - Asegurarse de que el rol de ejecución tenga permisos básicos de Lambda.

4. **Probar la función:**
   - Usar el test event en la consola de Lambda con los parámetros de ejemplo arriba.

## Pruebas Locales

Puedes probar localmente instalando `python-lambda-local`:

```
pip install python-lambda-local
lambda-local -f lambda_handler handler.py event.json
```

Donde `event.json` es un archivo con el evento de prueba.

## IDs de Películas Disponibles

- 1: Inception
- 2: The Dark Knight
- 3: Interstellar
- 4: Pulp Fiction
- 5: The Shawshank Redemption