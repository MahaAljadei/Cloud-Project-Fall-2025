import json
import boto3

s3 = boto3.client("s3", region_name="eu-north-1")
BUCKET_NAME = "securebox-maha"

def lambda_handler(event, context):
    print("EVENT:", event)

    # HTTP API body handling
    if "body" in event and event["body"]:
        body = json.loads(event["body"]) if isinstance(event["body"], str) else event["body"]
    else:
        return {"statusCode": 400, "body": json.dumps({"message": "Missing request body"})}

    key = body.get("key")
    if not key:
        return {"statusCode": 400, "body": json.dumps({"message": "key is required"})}

    # Optional: customize expiry (default 5 minutes)
    expires_in = int(body.get("expiresIn", 300))
    if expires_in < 60: expires_in = 60
    if expires_in > 3600: expires_in = 3600

    try:
        download_url = s3.generate_presigned_url(
            ClientMethod="get_object",
            Params={
                "Bucket": BUCKET_NAME,
                "Key": key
            },
            ExpiresIn=expires_in
        )

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "downloadUrl": download_url,
                "key": key,
                "expiresIn": expires_in
            })
        }

    except Exception as e:
        print("ERROR:", str(e))
        return {"statusCode": 500, "body": json.dumps({"message": "Failed to generate download URL"})}
