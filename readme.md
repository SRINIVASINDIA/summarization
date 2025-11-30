# Document Summarization Tool

A simple Streamlit application that summarizes content from multiple sources using AWS Bedrock's Claude AI models.

## Features

- **Three Input Methods:**
  - 📄 Upload PDF or DOCX files
  - 📝 Paste text directly
  - 🌐 Extract content from article URLs

- **AI-Powered Summarization:** Uses AWS Bedrock with Claude 3.7 Sonnet model

## Prerequisites

- Python 3.8 or higher
- AWS Account with Bedrock access
- AWS credentials configured (via AWS CLI, environment variables, or IAM role)

## Installation

1. Install dependencies:
```bash
pip install -r simple_requirements.txt
```

2. Configure AWS credentials:
```bash
aws configure
```

Make sure your AWS account has access to Amazon Bedrock and the Claude models.

## Usage

1. Run the application:
```bash
streamlit run simple_app.py
```

2. Select your input method:
   - **Upload File:** Choose a PDF or DOCX file
   - **Paste Text:** Copy and paste text directly
   - **Article URL:** Enter a web article URL

3. Enter your summarization instructions (e.g., "Summarize in 3 bullet points")

4. Click "Summarize" to generate the summary

## File Structure

- `simple_app.py` - Streamlit UI application
- `simple_lib.py` - Backend library for AWS Bedrock integration
- `simple_requirements.txt` - Python dependencies
- `simple_readme.md` - This file

## Dependencies

- **streamlit** - Web UI framework
- **boto3** - AWS SDK for Python
- **requests** - HTTP library for fetching URLs
- **beautifulsoup4** - HTML parsing for URL content extraction

## Notes

- The application uses the Claude 3.7 Sonnet model by default
- Maximum token output is set to 2000 tokens
- Temperature is set to 0 for consistent, deterministic outputs
- URL fetching includes a 10-second timeout
- File names are automatically sanitized to meet AWS Bedrock requirements

## Troubleshooting

**403 Forbidden Error on URLs:**
- The app includes a User-Agent header to avoid blocking
- Some websites may still block automated requests

**AWS Credentials Error:**
- Ensure AWS credentials are properly configured
- Verify Bedrock access in your AWS account

**Model Not Found:**
- Check that the Claude model is available in your AWS region
- Update the model ID in `simple_lib.py` if needed
