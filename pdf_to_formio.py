#!/usr/bin/env python3
"""
PDF Form to Form.io Converter using Claude via AWS Bedrock
Sends PDF directly to Claude for intelligent conversion to Form.io JSON schema
"""

import sys
import json
import base64
import boto3


def read_pdf_as_base64(pdf_path):
    """Read PDF file and encode as base64"""
    try:
        with open(pdf_path, 'rb') as f:
            pdf_data = f.read()
        return base64.b64encode(pdf_data).decode('utf-8')
    except Exception as e:
        print(f"Error reading PDF: {e}")
        sys.exit(1)


def convert_with_claude(pdf_base64, aws_region="us-east-1"):
    """Use Claude via AWS Bedrock to convert PDF to Form.io schema"""
    
    bedrock = boto3.client(
        service_name='bedrock-runtime',
        region_name=aws_region
    )
    
    prompt = """You are a form conversion expert. Analyze the PDF form and convert it into a Form.io JSON schema.

Create a valid Form.io schema with the following requirements:
- Use appropriate Form.io component types (textfield, email, number, select, checkbox, radio, textarea, date, phoneNumber, etc.)
- Infer field types from labels and context (e.g., "Email" → email type, "Phone" → phoneNumber)
- Create proper validation rules where appropriate (required fields, email format, etc.)
- Use clear, user-friendly labels
- Generate appropriate field keys (lowercase, underscores, no spaces)
- Maintain the logical order and grouping of fields from the PDF

Return ONLY valid JSON with NO additional text, in this exact format:
{
  "title": "Form Title",
  "display": "form",
  "type": "form",
  "components": [
    {
      "label": "Field Label",
      "key": "field_key",
      "type": "textfield",
      "input": true,
      "tableView": true
    }
  ]
}"""
    
    request_body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 8192,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": "application/pdf",
                            "data": pdf_base64
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]
    }
    
    try:
        response = bedrock.invoke_model(
            modelId="us.anthropic.claude-sonnet-4-5-20250929-v1:0",
            body=json.dumps(request_body)
        )
        
        response_body = json.loads(response['body'].read())
        claude_response = response_body['content'][0]['text']
        
        # Extract JSON from response
        json_start = claude_response.find('{')
        json_end = claude_response.rfind('}') + 1
        
        if json_start != -1 and json_end > json_start:
            json_str = claude_response[json_start:json_end]
            
            # Try to parse JSON
            try:
                formio_schema = json.loads(json_str)
                return formio_schema
            except json.JSONDecodeError as je:
                print(f"JSON parsing error at line {je.lineno}, column {je.colno}: {je.msg}")
                print("\nClaude's response:")
                print(claude_response)
                print("\n\nAttempting to fix JSON...")
                
                # Save raw response for debugging
                with open('claude_response_debug.txt', 'w') as f:
                    f.write(claude_response)
                print("Raw response saved to: claude_response_debug.txt")
                
                # Try to fix common JSON issues
                import re
                # Remove trailing commas before closing brackets
                json_str = re.sub(r',(\s*[}\]])', r'\1', json_str)
                
                try:
                    formio_schema = json.loads(json_str)
                    print("✓ JSON fixed successfully!")
                    return formio_schema
                except Exception as fix_error:
                    print(f"Could not auto-fix JSON: {fix_error}")
                    print("Please check claude_response_debug.txt")
                    sys.exit(1)
        else:
            print("Error: Could not extract JSON from Claude response")
            print(claude_response)
            sys.exit(1)
    
    except json.JSONDecodeError as e:
        print(f"JSON parsing error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error calling AWS Bedrock: {e}")
        print("Make sure you have:")
        print("1. AWS credentials configured (aws configure)")
        print("2. Access to Claude 4.5 Sonnet in your AWS region")
        print("3. Proper IAM permissions for bedrock:InvokeModel")
        sys.exit(1)


def convert_pdf_to_formio(pdf_path, output_path=None, aws_region="us-east-1"):
    """Main conversion function"""
    print(f"Converting PDF form: {pdf_path}")
    print("Reading PDF file...")
    
    # Read PDF as base64
    pdf_base64 = read_pdf_as_base64(pdf_path)
    
    print("Sending PDF to Claude via AWS Bedrock...")
    
    # Use Claude to convert to Form.io
    formio_schema = convert_with_claude(pdf_base64, aws_region)
    
    print(f"✓ Conversion complete!")
    
    # Output to file or stdout
    if output_path:
        with open(output_path, 'w') as f:
            json.dump(formio_schema, f, indent=2)
        print(f"Form.io schema saved to: {output_path}")
    else:
        print("\nForm.io Schema:")
        print(json.dumps(formio_schema, indent=2))


def main():
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_formio.py <input.pdf> [output.json] [aws-region]")
        print("\nExample:")
        print("  python pdf_to_formio.py form.pdf output.json us-east-1")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None
    aws_region = sys.argv[3] if len(sys.argv) > 3 else "us-east-1"
    
    convert_pdf_to_formio(pdf_path, output_path, aws_region)


if __name__ == "__main__":
    main()
