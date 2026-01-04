import os
import google.generativeai as genai
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

# Configure Gemini API
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    api_key = "<Your Gemini API Key Here>"  # Replace with your actual key
    print("Warning: GEMINI_API_KEY not found in environment. Using placeholder.")
    
genai.configure(api_key=api_key)

# Load model once - automatically find available model
try:
    # Use gemini-2.5-flash-lite for better free tier quota
    model_name = "gemini-2.5-flash-lite"
    print(f"Using model: {model_name}")
    model = genai.GenerativeModel(model_name)
except Exception as e:
    print(f"Error loading models: {e}")
    # Fallback to gemini-2.5-flash-lite
    model = genai.GenerativeModel("gemini-2.5-flash-lite")

# Cache for recent responses to reduce API calls
response_cache = {}
CACHE_DURATION = 300  # 5 minutes in seconds

def aiProcess(command, retry_count=0, max_retries=2):
    """
    Process command using Gemini API with retry logic and caching.
    
    Args:
        command: User's command to process
        retry_count: Current retry attempt
        max_retries: Maximum number of retries for quota errors
    
    Returns:
        str: Response from the AI or an error message
    """
    try:
        if model is None:
            return "Model not available. Please check your API key."
        
        # Check cache first to reduce API calls
        if command in response_cache:
            cached_response, timestamp = response_cache[command]
            if time.time() - timestamp < CACHE_DURATION:
                print(f"[Cache] Using cached response for: {command}")
                return cached_response
        
        response = model.generate_content(
            f"You are a virtual assistant named ALPHA. "
            f"Give short and clear responses.\nUser: {command}"
        )
        
        result = response.text
        
        # Cache the response
        response_cache[command] = (result, time.time())
        
        return result
        
    except Exception as e:
        error_str = str(e)
        
        # Handle quota exceeded error (429)
        if "429" in error_str or "quota" in error_str.lower():
            print(f"API Quota exceeded. Retry {retry_count + 1}/{max_retries}")
            
            if retry_count < max_retries:
                # Extract retry delay from error message if available
                retry_delay = 11  # Default 11 seconds
                if "retry_delay" in error_str or "Retry in" in error_str:
                    retry_delay = 12  # Wait a bit longer
                
                print(f"Waiting {retry_delay} seconds before retry...")
                time.sleep(retry_delay)
                return aiProcess(command, retry_count + 1, max_retries)
            else:
                return "I've reached my request limit. Please try again in a moment."
        
        # Handle other API errors
        print(f"Error calling Gemini API: {e}")
        return "Sorry, I couldn't process that request right now."


