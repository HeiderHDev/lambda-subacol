import json
from mock_data import POPULAR_MOVIES, MOVIE_DETAILS

def lambda_handler(event, context):
    try:
        endpoint = event.get('endpoint')
        if not endpoint:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Parámetro "endpoint" es requerido. Valores válidos: "popular" o "details"'})
            }

        if endpoint == 'popular':
            page = event.get('page', 1)
            response = POPULAR_MOVIES.copy()
            response['page'] = page
            return {
                'statusCode': 200,
                'body': json.dumps(response)
            }

        elif endpoint == 'details':
            movie_id = event.get('movieId')
            if not movie_id:
                return {
                    'statusCode': 400,
                    'body': json.dumps({'error': 'Parámetro "movieId" es requerido para endpoint "details"'})
                }
            
            try:
                movie_id = int(movie_id)
            except ValueError:
                return {
                    'statusCode': 400,
                    'body': json.dumps({'error': 'movieId debe ser un número entero'})
                }

            if movie_id not in MOVIE_DETAILS:
                return {
                    'statusCode': 404,
                    'body': json.dumps({'error': f'Película con ID {movie_id} no encontrada'})
                }

            return {
                'statusCode': 200,
                'body': json.dumps(MOVIE_DETAILS[movie_id])
            }

        else:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Endpoint no válido. Valores válidos: "popular" o "details"'})
            }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': f'Error interno del servidor: {str(e)}'})
        }