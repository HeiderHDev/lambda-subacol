# Eventos de Prueba

Archivos JSON para probar la función Lambda.

## Archivos Disponibles

### Casos Exitosos (Status 200)

| Archivo | Descripción |
|---------|-------------|
| `popular.json` | Películas populares página 1 |
| `popular-page2.json` | Películas populares página 2 |
| `details-valid.json` | Detalles película ID: 1 |
| `details-all-movies.json` | Detalles película ID: 2 |

### Casos de Error

| Archivo | Descripción | Status |
|---------|-------------|--------|
| `details-invalid.json` | Película inexistente ID: 999 | 404 |
| `invalid-endpoint.json` | Endpoint inválido | 400 |
| `missing-endpoint.json` | Sin parámetro endpoint | 400 |

## Uso

### Con python-lambda-local
```bash
python -m lambda_local.main -f lambda_handler handler.py events/popular.json
```

### Con script de pruebas
```bash
python test_events.py
```

## IDs de Películas Disponibles

| ID | Título |
|----|--------|
| 1  | Inception |
| 2  | The Dark Knight |
| 3  | Interstellar |
| 4  | Pulp Fiction |
| 5  | The Shawshank Redemption |