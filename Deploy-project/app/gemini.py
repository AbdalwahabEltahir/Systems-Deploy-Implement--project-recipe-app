import google.generativeai as genai
import os
import json

def generate_recipes(ingredients: list, pantry: list) -> list:
    genai.configure(api_key=os.environ.get("AIzaSyBVVSyOYqJXHN7-jzjC2CJgvkXpdZRGxJA"))
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    I have these main ingredients: {', '.join(ingredients)}
    My pantry also has: {', '.join(pantry) if pantry else 'basic staples like salt, pepper, oil'}

    Suggest 3 creative recipes I can make using these.
    For each recipe return ONLY valid JSON with this exact structure:
    [
      {{
        "name": "Recipe Name",
        "cook_time": "30 minutes",
        "ingredients": ["item 1", "item 2"],
        "steps": ["Step 1", "Step 2"],
        "nutrition_tip": "One helpful tip"
      }}
    ]
    Return only the JSON array, no other text.
    """

    response = model.generate_content(prompt)
    text = response.text.strip()

    # Strippingpytho markdown code fences if Gemini adds them
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]

    return json.loads(text)