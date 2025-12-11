import os 
import time
from google import genai
from google.genai import types
import config


def generate_response(prompt,temperature=0.5):
    try:
        client = genai.Client(api_key=config.GEMINI_API_KEY)


        contents = [types.content(role="user",parts=[types.Part.from_text(text=prompt)])]

        generate_content_config = types.GenerateContentConfig(temperature=temperature,response_mime_type="textplain")

        response = client.models.generate_content(model="gemini-2.5-flash",contents=contents,config=generate_content_config,)

        return response.text
    except Exception as e:
        return f"Error generating response:(str(e))"
    
def temperature_prompt_activity():
    """Interactive activity to explore temperature settings and instruction-based prompts"""

    print("="*80)
    print("\nln this activity,we'll explore:")
    print("1.How temperature affects Ai creativity and randomness")
    print("2.How instruction-based prompts can control AI outputs")

    print("\n"+"-*40")
    print('PART 1:TEMPERATURE EXPLORATION')
    print("-"*40)

    base_prompt = input("\")

