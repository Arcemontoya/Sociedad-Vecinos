import json
import boto3
import secrets
from datetime import datetime
import os

dynamodb = boto3.client("dynamodb")
TABLE_NAME = os.environ["TABLE_NAME"]


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))

        # Validaciones
        if "nombre" not in body:
            return respond(400, {"message": "El campo 'nombre' es obligatorio."})

        if "userId" not in body or "userNombre" not in body:
            return respond(400, {"message": "Datos del usuario requeridos: userId y userNombre."})

        # Generar código único de 6 caracteres (hexadecimal)
        codigo = secrets.token_hex(3).upper()

        PK = f"COMUNIDAD#{codigo}"
        SK = "METADATA"

        item = {
            "PK": {"S": PK},
            "SK": {"S": SK},
            "Codigo": {"S": codigo},
            "Nombre": {"S": body["nombre"]},
            "FechaCreacion": {"S": datetime.utcnow().isoformat()},
            "CreadorId": {"S": body["userId"]},
            "CreadorNombre": {"S": body["userNombre"]},
            "Rol": {"S": "miembro"},  # << NUEVO
        }

        # Insert con condición para evitar duplicados
        dynamodb.put_item(
            TableName=TABLE_NAME,
            Item=item,
            ConditionExpression="attribute_not_exists(PK)"
        )

        return respond(201, {
            "message": "Comunidad creada",
            "codigo": codigo,
            "creador": {
                "id": body["userId"],
                "nombre": body["userNombre"]
            }
        })

    except Exception as e:
        return respond(500, {"message": "Error al crear la comunidad", "error": str(e)})


# -----------------------------------------------------
# Respuesta con CORS
# -----------------------------------------------------
def respond(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type,Authorization",
            "Access-Control-Allow-Methods": "OPTIONS,POST,GET",
        },
        "body": json.dumps(body)
    }
