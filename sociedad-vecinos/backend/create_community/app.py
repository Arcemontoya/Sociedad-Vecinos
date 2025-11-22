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

        if "nombre" not in body:
            return respond(400, {"message": "El campo 'nombre' es obligatorio."})

        # -------------------------------
        # 🔐 Obtener claims del JWT Cognito
        # -------------------------------
        claims = event["requestContext"]["authorizer"]["jwt"]["claims"]

        user_id = claims.get("sub")
        user_email = claims.get("email")
        user_name = claims.get("name")
        phone_number = claims.get("phone_number")

        if not user_id:
            return respond(401, {"message": "No se pudo obtener el usuario del token."})

        # -------------------------------
        #  Generar código único
        # -------------------------------
        codigo = secrets.token_hex(3).upper()

        PK = f"COMUNIDAD#{codigo}"
        SK = "METADATA"

        item = {
            "PK": {"S": PK},
            "SK": {"S": SK},
            "Codigo": {"S": codigo},
            "Nombre": {"S": body["nombre"]},
            "FechaCreacion": {"S": datetime.utcnow().isoformat()},
            "CreadorId": {"S": user_id},
            "CreadorEmail": {"S": user_email or "N/A"},
            "CreadorNombre": {"S": user_name or "N/A"},
            "CreadorTelefono": {"S": phone_number or "N/A"},
            "Rol": {"S": "admin"},  # << NUEVO
        }

        dynamodb.put_item(
            TableName=TABLE_NAME,
            Item=item,
            ConditionExpression="attribute_not_exists(PK)"
        )

        return respond(201, {
            "message": "Comunidad creada",
            "codigo": codigo,
            "creador": {
                "id": user_id,
                "email": user_email,
                "name": user_name,
                "phone_number": phone_number,
            }
        })

    except Exception as e:
        return respond(500, {"message": "Error al crear la comunidad", "error": str(e)})


# -----------------------------------------------------
# CORS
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
