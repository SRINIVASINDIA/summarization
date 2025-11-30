import boto3
import requests
from bs4 import BeautifulSoup

def get_summary(content, input_text, option):
    """
    Generate summary based on input type
    
    Args:
        content: File object, text string, or URL string
        input_text: User's summarization instructions
        option: "Upload File", "Paste Text", or "Article URL"
    
    Returns:
        str: Generated summary
    """
    session = boto3.Session()
    bedrock = session.client(service_name='bedrock-runtime')
    
    if option == "Upload File":
        # Handle file upload (PDF or DOCX)
        file_bytes = content.read()
        file_format = "pdf" if content.name.endswith('.pdf') else "docx"
        
        # Sanitize filename to meet AWS Bedrock requirements
        import re
        safe_name = re.sub(r'[^a-zA-Z0-9\s\-\(\)\[\]]', '', content.name)
        safe_name = re.sub(r'\s+', ' ', safe_name).strip()
        if not safe_name:
            safe_name = f"document.{file_format}"
        
        doc_message = {
            "role": "user",
            "content": [
                {
                    "document": {
                        "name": safe_name,
                        "format": file_format,
                        "source": {
                            "bytes": file_bytes
                        }
                    }
                },
                {"text": input_text}
            ]
        }
        
    elif option == "Paste Text":
        # Handle direct text input
        doc_message = {
            "role": "user",
            "content": [
                {"text": f"{input_text}\n\nContent to summarize:\n{content}"}
            ]
        }
        
    elif option == "Article URL":
        # Handle URL - fetch and extract text
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(content, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            # Clean up whitespace
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            doc_message = {
                "role": "user",
                "content": [
                    {"text": f"{input_text}\n\nContent to summarize:\n{text}"}
                ]
            }
        except Exception as e:
            return f"Error fetching URL: {str(e)}"
    
    # Call Bedrock API
    try:
        response = bedrock.converse(
            modelId="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
            messages=[doc_message],
            inferenceConfig={
                "maxTokens": 2000,
                "temperature": 0
            }
        )
        return response['output']['message']['content'][0]['text']
    except Exception as e:
        return f"Error generating summary: {str(e)}"
