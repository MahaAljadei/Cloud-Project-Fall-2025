import json
import boto3
import os
import time

s3 = boto3.client("s3", region_name="eu-north-1")

BUCKET_NAME = "securebox-maha"   # make sure this is correct


def lambda_handler(event, context):
    print("EVENT:", event)

    # HTTP API may send body as string
    if "body" in event and event["body"]:
        if isinstance(event["body"], str):
            body = json.loads(event["body"])
        else:
            body = event["body"]
    else:
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "Missing request body"})
        }

    filename = body.get("filename")
    content_type = body.get("contentType", "application/octet-stream")

    if not filename:
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "Filename is required"})
        }

    user_id = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    object_key = f"uploads/{user_id}/{int(time.time())}-{filename}"

    try:
        upload_url = s3.generate_presigned_url(
            ClientMethod="put_object",
            Params={
                "Bucket": BUCKET_NAME,
                "Key": object_key,
                "ContentType": content_type
            },
            ExpiresIn=300  # 5 minutes
        )

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "uploadUrl": upload_url,
                "key": object_key
            })
        }

    except Exception as e:
        print("ERROR:", str(e))
        return {
            "statusCode": 500,
            "body": json.dumps({"message": "Failed to generate upload URL"})
        }