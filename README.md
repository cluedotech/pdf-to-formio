# PDF to Form.io Converter

Convert PDF forms to Form.io JSON schema using Claude 3.5 Sonnet via AWS Bedrock. Claude analyzes your PDF visually and generates intelligent Form.io schemas with proper field types, validation, and structure.

## Features

- 🤖 Uses Claude's vision capabilities to understand PDF forms
- 📄 No PDF parsing libraries needed - Claude reads PDFs natively
- 🎯 Intelligent field type inference (email, phone, date, etc.)
- ✅ Automatic validation rules based on field context
- 🏗️ Maintains logical form structure and grouping
- 🔧 Handles complex forms, scanned documents, and visual layouts

## Prerequisites

1. **AWS Account** with Bedrock access
2. **AWS CLI configured** with credentials:
   ```bash
   aws configure
   ```
3. **IAM permissions** for `bedrock:InvokeModel`
4. **Claude 3.5 Sonnet access** enabled in your AWS region

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pdf-to-formio.git
cd pdf-to-formio

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Output to console
python pdf_to_formio.py input.pdf

# Save to file
python pdf_to_formio.py input.pdf output.json

# Specify AWS region
python pdf_to_formio.py input.pdf output.json us-west-2
```

## How It Works

1. Reads PDF file and encodes it as base64
2. Sends PDF directly to Claude 3.5 Sonnet via AWS Bedrock
3. Claude analyzes the form visually and generates Form.io schema
4. Outputs valid Form.io JSON with proper field types and validation

## Example Output

```json
{
  "title": "Contact Form",
  "display": "form",
  "type": "form",
  "components": [
    {
      "label": "Email Address",
      "key": "email",
      "type": "email",
      "input": true,
      "tableView": true,
      "validate": {
        "required": true
      }
    },
    {
      "label": "Phone Number",
      "key": "phone_number",
      "type": "phoneNumber",
      "input": true,
      "tableView": true
    }
  ]
}
```

## Supported Form.io Components

Claude can generate various Form.io component types:
- `textfield` - Text input
- `email` - Email input with validation
- `phoneNumber` - Phone number input
- `number` - Numeric input
- `textarea` - Multi-line text
- `select` - Dropdown/select
- `checkbox` - Checkbox
- `radio` - Radio buttons
- `date` - Date picker
- `signature` - Signature field

## Troubleshooting

If you encounter errors:

1. **AWS Credentials**: Ensure `aws configure` is set up correctly
2. **Bedrock Access**: Verify Claude 3.5 Sonnet is enabled in your region
3. **IAM Permissions**: Check you have `bedrock:InvokeModel` permission
4. **JSON Errors**: Check `claude_response_debug.txt` for Claude's raw output

## License

MIT License - see [LICENSE](LICENSE) file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Built with [Claude 3.5 Sonnet](https://www.anthropic.com/claude) via AWS Bedrock
- Generates schemas for [Form.io](https://form.io/)
