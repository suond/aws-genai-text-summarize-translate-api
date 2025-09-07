import boto3
import json
import os

# Initialize Bedrock client
bedrock = boto3.client(service_name="bedrock-runtime")

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        text = body.get("text", "").strip()
        if not text:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing 'text' field"})
            }
        resource_path = event.get("resource", "").lower()
        print(f"resource path: {resource_path}")
        target_lang = body.get("lang", "Spanish")
        prompt = None


        # Build prompt
        if resource_path == "/summarize":
            prompt = f"Summarize the following text in 3-4 sentences:\n\n{text}"
        elif resource_path == "/translate":
            prompt = f"Translate the following text into {target_lang}:\n\n{text}"
        else:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Unknown API path"})
            }
        
        # Debug log
        print(f"Prompt sent to Bedrock: {prompt[:200]}")
        
        # Call Titan Lite model
        response = bedrock.invoke_model(
            modelId="amazon.titan-text-lite-v1",
            body=json.dumps({
                "inputText": prompt,
                "textGenerationConfig": {
                    "temperature": 0.7,
                    "maxTokenCount": 300,
                    "topP": 0.9
                }
            })
        )

        model_output = json.loads(response["body"].read())
        output_text = model_output.get("results", [{}])[0].get("outputText", "").strip()

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "resource": resource_path,
                "original_text": text,
                "result": output_text
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
