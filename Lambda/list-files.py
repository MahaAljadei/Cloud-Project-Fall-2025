import json
import boto3

s3 = boto3.client("s3", region_name="eu-north-1")
BUCKET = "securebox-maha"

def lambda_handler(event, context):

    user_id = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    prefix = f"uploads/{user_id}/"

    response = s3.list_objects_v2(
        Bucket=BUCKET,
        Prefix=prefix
    )

    files = []
    for obj in response.get("Contents", []):
        files.append({
            "key": obj["Key"],
            "name": obj["Key"].split("/")[-1],
            "size": obj["Size"],
            "lastModified": obj["LastModified"].isoformat()
        })

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(files)
    }
