# Importing necessary modules and libraries
from flask import Flask, request, jsonify
import json
import os
import requests
from contextlib import contextmanager
import subprocess
import joblib
import time
from together import Together
import weaviate

def make_url():
    import os
    ip = os.environ['HOSTNAME'].split('.')[0][3:]
    port = 6006  # Phoenix service port
    url = os.environ['REV_PROXY_BASE_DOMAIN'].format(ip=ip, port=port)
    BOLD = "\033[1m"
    RESET = "\033[0m"
    
    print(f"{BOLD}FOLLOW THIS URL TO OPEN THE UI: {url}{RESET}")

def restart_kernel():
    # This forces the kernel to restart by exiting Python
    import os
    os._exit(00)  # Exiting the Python process itself

# Define utility functions and classes
def generate_with_single_input(prompt: str, role: str = 'user', top_p: float = None, temperature: float = None,
                               max_tokens: int = 500, model: str = "meta-llama/Llama-3.2-3B-Instruct-Turbo",
                               together_api_key=None, **kwargs):
    # Remove None parameters for Together API - don't set to string 'none'
    if top_p is None:
        payload_top_p = None
    else:
        payload_top_p = top_p
    if temperature is None:
        payload_temperature = None
    else:
        payload_temperature = temperature

    payload = {
        "model": model,
        "messages": [{'role': role, 'content': prompt}],
        "max_tokens": max_tokens,
        **kwargs
    }
    # Only add temperature and top_p if they're not None
    if payload_temperature is not None:
        payload["temperature"] = payload_temperature
    if payload_top_p is not None:
        payload["top_p"] = payload_top_p
    if (not together_api_key) and ('TOGETHER_API_KEY' not in os.environ):
        url = os.path.join('http://jupyter-api-proxy.internal.dlai/rev-proxy/together', 'v1/chat/completions')
        response = requests.post(url, json=payload, verify=False)
        if not response.ok:
            raise Exception(f"Error while calling LLM: f{response.text}")
        try:
            json_dict = json.loads(response.text)
        except Exception as e:
            raise Exception(f"Failed to get correct output from LLM call.\nException: {e}")
    else:
        if together_api_key is None:
            together_api_key = os.environ['TOGETHER_API_KEY']
        client = Together(api_key=together_api_key)
        json_dict = client.chat.completions.create(**payload).model_dump()
        json_dict['choices'][-1]['message']['role'] = json_dict['choices'][-1]['message']['role'].name.lower()
    try:
        output_dict = {'role': json_dict['choices'][-1]['message']['role'],
                       'content': json_dict['choices'][-1]['message']['content'],
                      'total_tokens':json_dict['usage']['total_tokens']}
    except Exception as e:
        raise Exception(f"Failed to get correct output dict. Please try again. Error: {e}")
    return output_dict


# Define utility functions and classes
def generate_embedding(prompt: str, model: str = "BAAI/bge-base-en-v1.5", together_api_key = None, **kwargs):
    payload = {
        "model": model,
        "input": prompt,
        **kwargs
    }
    if (not together_api_key) and ('TOGETHER_API_KEY' not in os.environ):
        url = os.path.join('http://jupyter-api-proxy.internal.dlai/rev-proxy/together', 'v1/embeddings')
        response = requests.post(url, json=payload, verify=False)
        if not response.ok:
            raise Exception(f"Error while calling LLM: f{response.text}")
        try:
            json_dict = json.loads(response.text)
            return json_dict['data'][0]['embedding']
        except Exception as e:
            raise Exception(f"Failed to get correct output from LLM call.\nException: {e}")
    else:
        if together_api_key is None:
            together_api_key = os.environ['TOGETHER_API_KEY']
        client = Together(api_key=together_api_key)
        try:
            json_dict = client.embeddings.create(**payload).model_dump()
            return json_dict['data'][0]['embedding']
        except Exception as e:
            raise Exception(f"Failed to get correct output from LLM call.\nException: {e}")

def query_llm_with_fallback(prompt, model="meta-llama/Llama-3.2-3B-Instruct-Turbo"):
    """
    LLM query function with fallback to existing working generate_with_single_input.
    First tries proxy, then falls back to existing function.
    """
    try:
        # Try proxy first (same as working ungraded labs)
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": "You are a helpful assistant from a customer support."},
                {"role": "user", "content": prompt},
            ],
            "max_tokens": 500
        }
        
        url = os.path.join('http://jupyter-api-proxy.internal.dlai/rev-proxy/together', 'v1/chat/completions')
        response = requests.post(url, json=payload, verify=False, timeout=10)
        
        if response.ok:
            json_dict = json.loads(response.text)
            return json_dict['choices'][0]['message']['content']
    
    except Exception as proxy_error:
        print(f"Proxy unavailable, using fallback: {proxy_error}")
    
    # Fallback to existing working function
    try:
        result = generate_with_single_input(prompt, model=model, max_tokens=500)
        return result['content']
    except Exception as e:
        raise Exception(f"Both proxy and fallback failed. Error: {e}")

def generate_rag_response(prompt: str,
                         role: str = 'user',
                         top_p: float = None,
                         temperature: float = None,
                         max_tokens: int = 500,
                         model: str = "meta-llama/Llama-3.2-3B-Instruct-Turbo",
                         together_api_key = None,
                         **kwargs):
    """
    RAG-specific LLM function based on Module 1 working pattern.
    Designed to work with context from Weaviate retrieval.
    """
    # Remove None parameters for Together API - don't set to string 'none'
    if top_p is None:
        payload_top_p = None
    else:
        payload_top_p = top_p
    if temperature is None:
        payload_temperature = None
    else:
        payload_temperature = temperature

    payload = {
        "model": model,
        "messages": [{'role': role, 'content': prompt}],
        "max_tokens": max_tokens,
        **kwargs
    }
    # Only add temperature and top_p if they're not None
    if payload_temperature is not None:
        payload["temperature"] = payload_temperature
    if payload_top_p is not None:
        payload["top_p"] = payload_top_p

    if (not together_api_key) and ('TOGETHER_API_KEY' not in os.environ):
        url = os.path.join('http://jupyter-api-proxy.internal.dlai/rev-proxy/together', 'v1/chat/completions')
        response = requests.post(url, json=payload, verify=False)
        if not response.ok:
            raise Exception(f"Error while calling LLM: {response.text}")
        try:
            json_dict = json.loads(response.text)
        except Exception as e:
            raise Exception(f"Failed to get correct output from LLM call.\nException: {e}\nResponse: {response.text}")
    else:
        if together_api_key is None:
            together_api_key = os.environ['TOGETHER_API_KEY']
        client = Together(api_key=together_api_key)
        json_dict = client.chat.completions.create(**payload).model_dump()
        json_dict['choices'][-1]['message']['role'] = json_dict['choices'][-1]['message']['role'].name.lower()

    try:
        output_dict = {'role': json_dict['choices'][-1]['message']['role'], 'content': json_dict['choices'][-1]['message']['content']}
    except Exception as e:
        raise Exception(f"Failed to get correct output dict. Please try again. Error: {e}")
    return output_dict

def cleanup_phoenix_projects():
    """
    Cleanup function to resolve Phoenix project ID conflicts.
    Creates fresh Phoenix session with unique project name.
    """
    try:
        import phoenix as px
        import time
        # Stop any existing Phoenix sessions
        px.close_app()
        time.sleep(2)  # Brief pause for cleanup
        print("Phoenix cleanup completed")
    except Exception as e:
        print(f"Phoenix cleanup warning: {e}")

def setup_faq_collection():
    """
    Sets up the Weaviate FAQ collection with data from faq.joblib.
    This function should be called to ensure the collection exists before using it.
    """
    try:
        # Connect to Weaviate
        client = weaviate.connect_to_local(port=8079, grpc_port=50050)
        
        # Check if collection already exists
        if client.collections.exists("Faq"):
            print("FAQ collection already exists")
            client.close()
            return
        
        # Create the collection with proper schema
        collection = client.collections.create(
            name="Faq",
            properties=[
                weaviate.classes.config.Property(
                    name="question",
                    data_type=weaviate.classes.config.DataType.TEXT,
                ),
                weaviate.classes.config.Property(
                    name="answer", 
                    data_type=weaviate.classes.config.DataType.TEXT,
                ),
                weaviate.classes.config.Property(
                    name="type",
                    data_type=weaviate.classes.config.DataType.TEXT,
                ),
            ],
            vectorizer_config=weaviate.classes.config.Configure.Vectorizer.text2vec_transformers()
        )
        
        # Load FAQ data from joblib file
        import os
        faq_file_path = os.path.join(os.path.dirname(__file__), "faq.joblib")
        faq_data = joblib.load(faq_file_path)
        
        # Insert data into collection
        collection.data.insert_many(faq_data)
        
        print(f"Successfully created FAQ collection with {len(faq_data)} items")
        client.close()
        
    except Exception as e:
        print(f"Error setting up FAQ collection: {e}")
        if 'client' in locals():
            client.close()
        raise