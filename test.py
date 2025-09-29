#!/usr/bin/env python3

import json
from handler import lambda_handler

def test_popular():
    print("Probando endpoint 'popular'...")
    event = {"endpoint": "popular", "page": 1}
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print("Response Body:")
    print(json.dumps(json.loads(response['body']), indent=2))
    print("\n" + "="*50 + "\n")

def test_details_valid():
    print("Probando endpoint 'details' con ID válido...")
    event = {"endpoint": "details", "movieId": 1}
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print("Response Body:")
    print(json.dumps(json.loads(response['body']), indent=2))
    print("\n" + "="*50 + "\n")

def test_details_invalid():
    print("Probando endpoint 'details' con ID inválido...")
    event = {"endpoint": "details", "movieId": 999}
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print("Response Body:")
    print(json.dumps(json.loads(response['body']), indent=2))
    print("\n" + "="*50 + "\n")

def test_invalid_endpoint():
    print("Probando endpoint inválido...")
    event = {"endpoint": "invalid"}
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print("Response Body:")
    print(json.dumps(json.loads(response['body']), indent=2))
    print("\n" + "="*50 + "\n")

def test_missing_endpoint():
    print("Probando sin endpoint...")
    event = {}
    response = lambda_handler(event, None)
    print(f"Status Code: {response['statusCode']}")
    print("Response Body:")
    print(json.dumps(json.loads(response['body']), indent=2))
    print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    test_popular()
    test_details_valid()
    test_details_invalid()
    test_invalid_endpoint()
    test_missing_endpoint()
    print("Pruebas completadas.")