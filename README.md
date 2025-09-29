# Lambda Subacol - Simulación API TheMovieDB

Función AWS Lambda que simula la API de TheMovieDB (TMDB), devolviendo datos predefinidos sin realizar llamadas reales a la API externa.

## Estructura del Proyecto

```
lambda-subacol/
├── handler.py          
├── mock_data.py        
├── test.py            
├── test_events.py     
├── requirements.txt   
├── events/            
│   ├── popular.json           
│   ├── popular-page2.json     
│   ├── details-valid.json     
│   ├── details-all-movies.json 
│   ├── details-invalid.json   
│   ├── invalid-endpoint.json  
│   ├── missing-endpoint.json  
│   └── README.md             
└── README.md          
```

## Endpoints Disponibles

### 1. Películas Populares
```json
{
  "endpoint": "popular",
  "page": 1
}
```

### 2. Detalles de Película
```json
{
  "endpoint": "details",
  "movieId": 1
}
```

## Películas Disponibles

| ID | Título | Año |
|----|--------|-----|
| 1  | Inception | 2010 |
| 2  | The Dark Knight | 2008 |
| 3  | Interstellar | 2014 |
| 4  | Pulp Fiction | 1994 |
| 5  | The Shawshank Redemption | 1994 |

## Códigos de Error

| Código | Descripción |
|--------|-------------|
| 400 | Parámetro faltante o inválido |
| 404 | Película no encontrada |
| 500 | Error interno del servidor |

## Cómo Probar Localmente

### Opción 1: Script básico
```bash
python test.py
```

### Opción 2: Script completo con eventos
```bash
python test_events.py
```

### Opción 3: Eventos individuales con python-lambda-local

**Instalar herramienta:**
```bash
pip install python-lambda-local
pip install setuptools
```

**Probar eventos:**
```bash
python -m lambda_local.main -f lambda_handler handler.py events/popular.json
python -m lambda_local.main -f lambda_handler handler.py events/details-valid.json
python -m lambda_local.main -f lambda_handler handler.py events/details-invalid.json
python -m lambda_local.main -f lambda_handler handler.py events/invalid-endpoint.json
python -m lambda_local.main -f lambda_handler handler.py events/missing-endpoint.json
```

### Opción 4: Prueba manual
```python
from handler import lambda_handler

event = {"endpoint": "popular", "page": 1}
response = lambda_handler(event, None)
print(response)
```

## Despliegue en AWS Lambda

### 1. Empaquetar
```bash
zip -r lambda-subacol.zip handler.py mock_data.py
```

### 2. Crear función Lambda
- **Nombre:** `lambda-subacol-tmdb`
- **Runtime:** Python 3.9+
- **Handler:** `handler.lambda_handler`
- **Subir:** `lambda-subacol.zip`

### 3. Eventos de prueba en AWS

**Popular:**
```json
{
  "endpoint": "popular",
  "page": 1
}
```

**Details:**
```json
{
  "endpoint": "details",
  "movieId": 1
}
```

**Error 404:**
```json
{
  "endpoint": "details",
  "movieId": 999
}
