# Lambda Subacol - Simulación API TheMovieDB

Función AWS Lambda que simula la API de TheMovieDB (TMDB), devolviendo datos predefinidos sin realizar llamadas reales a la API externa.

## 📁 Estructura del Proyecto

```
lambda-subacol/
├── handler.py          # Función Lambda principal
├── mock_data.py        # Datos simulados (películas y detalles)
├── test.py            # Script de pruebas locales
├── requirements.txt   # Dependencias (vacío - solo stdlib)
└── README.md          # Este archivo
```

## 🎯 Endpoints Disponibles

### 1. Películas Populares
Simula el endpoint `/movie/popular` de TMDB.

**Parámetros de entrada:**
```json
{
  "endpoint": "popular",
  "page": 1
}
```
- `endpoint` (requerido): Debe ser `"popular"`
- `page` (opcional): Número de página, por defecto es 1

**Respuesta exitosa (200):**
```json
{
  "page": 1,
  "results": [
    {
      "id": 1,
      "title": "Inception",
      "overview": "A thief who steals corporate secrets...",
      "release_date": "2010-07-16",
      "poster_path": "/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
      "backdrop_path": "/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
      "vote_average": 8.8,
      "vote_count": 32000,
      "adult": false,
      "genre_ids": [28, 878, 53],
      "original_language": "en",
      "original_title": "Inception",
      "popularity": 100.0,
      "video": false
    }
  ],
  "total_pages": 1,
  "total_results": 5
}
```

### 2. Detalles de Película
Simula el endpoint `/movie/{id}` de TMDB.

**Parámetros de entrada:**
```json
{
  "endpoint": "details",
  "movieId": 1
}
```
- `endpoint` (requerido): Debe ser `"details"`
- `movieId` (requerido): ID de la película (1-5 disponibles)

**Respuesta exitosa (200):**
```json
{
  "id": 1,
  "title": "Inception",
  "overview": "A thief who steals corporate secrets...",
  "release_date": "2010-07-16",
  "runtime": 148,
  "status": "Released",
  "tagline": "Your mind is the scene of the crime.",
  "budget": 160000000,
  "revenue": 836836967,
  "homepage": "http://www.inceptionmovie.com/",
  "imdb_id": "tt1375666",
  "genres": [
    {"id": 28, "name": "Action"},
    {"id": 878, "name": "Science Fiction"},
    {"id": 53, "name": "Thriller"}
  ],
  "production_companies": [...],
  "production_countries": [...],
  "spoken_languages": [...]
}
```

## 🎬 Películas Disponibles

| ID | Título | Año |
|----|--------|-----|
| 1  | Inception | 2010 |
| 2  | The Dark Knight | 2008 |
| 3  | Interstellar | 2014 |
| 4  | Pulp Fiction | 1994 |
| 5  | The Shawshank Redemption | 1994 |

## ⚠️ Códigos de Error

| Código | Descripción |
|--------|-------------|
| 400 | Parámetro faltante o inválido |
| 404 | Película no encontrada |
| 500 | Error interno del servidor |

**Ejemplos de respuestas de error:**

```json
{
  "error": "Parámetro \"endpoint\" es requerido. Valores válidos: \"popular\" o \"details\""
}
```

```json
{
  "error": "Película con ID 999 no encontrada"
}
```

## 🧪 Pruebas Locales

### Opción 1: Script de prueba incluido
```bash
python test.py
```

Este script ejecuta 5 casos de prueba automáticamente:
- ✅ Obtener películas populares
- ✅ Obtener detalles de película válida
- ❌ Solicitar película inexistente
- ❌ Usar endpoint inválido
- ❌ Omitir parámetro endpoint

### Opción 2: Prueba manual con Python
```python
from handler import lambda_handler

# Probar endpoint popular
event = {"endpoint": "popular", "page": 1}
response = lambda_handler(event, None)
print(response)

# Probar endpoint details
event = {"endpoint": "details", "movieId": 1}
response = lambda_handler(event, None)
print(response)
```

### Opción 3: Con python-lambda-local
```bash
pip install python-lambda-local

# Crear archivo event.json con el evento de prueba
echo '{"endpoint": "popular", "page": 1}' > event.json

# Ejecutar
python-lambda-local -f lambda_handler handler.py event.json
```

## 🚀 Despliegue en AWS Lambda

### 1. Empaquetar el código
```bash
cd lambda-subacol
zip -r lambda-subacol.zip handler.py mock_data.py
```

### 2. Crear función Lambda

**Por consola AWS:**
1. Ir a **AWS Lambda Console**
2. Clic en **"Crear función"**
3. Seleccionar **"Crear desde cero"**
4. Configurar:
   - **Nombre:** `lambda-subacol-tmdb`
   - **Runtime:** Python 3.9 o superior
   - **Arquitectura:** x86_64
5. Clic en **"Crear función"**
6. En **"Código"** → **"Cargar desde"** → **".zip file"**
7. Subir `lambda-subacol.zip`
8. En **"Configuración del tiempo de ejecución"**:
   - **Handler:** `handler.lambda_handler`

**Por AWS CLI:**
```bash
aws lambda create-function \
  --function-name lambda-subacol-tmdb \
  --runtime python3.9 \
  --handler handler.lambda_handler \
  --role arn:aws:iam::YOUR_ACCOUNT:role/lambda-execution-role \
  --zip-file fileb://lambda-subacol.zip
```

### 3. Configurar permisos
Asegurar que el rol de ejecución tenga la política:
- `AWSLambdaBasicExecutionRole` (para logs en CloudWatch)

### 4. Probar en AWS

**Evento de prueba 1 (Popular):**
```json
{
  "endpoint": "popular",
  "page": 1
}
```

**Evento de prueba 2 (Details):**
```json
{
  "endpoint": "details",
  "movieId": 1
}
```

**Evento de prueba 3 (Error 404):**
```json
{
  "endpoint": "details",
  "movieId": 999
}
```

## 📊 Diferencias con la API Real de TMDB

Esta simulación replica fielmente la estructura de respuestas de TMDB v3:

| Característica | Simulación | API Real |
|----------------|------------|----------|
| Estructura JSON | ✅ Idéntica | ✅ |
| genre_ids en /popular | ✅ Array de números | ✅ |
| genres en /details | ✅ Array de objetos | ✅ |
| Campos adicionales | ✅ Incluidos | ✅ |
| Autenticación | ❌ No requiere | ✅ API Key |
| Datos dinámicos | ❌ Estáticos | ✅ Actualizados |
| Paginación | ⚠️ Simulada | ✅ Funcional |

## 🔧 Configuración Adicional (Opcional)

### Aumentar timeout
Por defecto Lambda tiene 3 segundos. Para esta función es suficiente, pero puedes aumentarlo:
```bash
aws lambda update-function-configuration \
  --function-name lambda-subacol-tmdb \
  --timeout 10
```

### Agregar variables de entorno
Si deseas parametrizar valores:
```bash
aws lambda update-function-configuration \
  --function-name lambda-subacol-tmdb \
  --environment Variables={ENV=production}
```

## 🐛 Solución de Problemas

### Error: "Unable to import module 'handler'"
- Verificar que el archivo se llame exactamente `handler.py`
- Verificar que el handler esté configurado como `handler.lambda_handler`

### Error: "KeyError: 'endpoint'"
- Verificar que el evento JSON incluya el campo `endpoint`

### Respuesta vacía o None
- Verificar que estás parseando el `body` de la respuesta:
  ```python
  result = json.loads(response['body'])
  ```

## 📚 Referencias

- [TMDB API Documentation](https://developer.themoviedb.org/reference/intro/getting-started)
- [AWS Lambda Python](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)

