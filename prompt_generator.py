import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=GEMINI_API_KEY)

STYLE = (
    "digital illustration, cinematic lighting, professional corporate style, "
    "clean composition, high quality, modern aesthetic"
)

def generate_visual_prompt(scene_text):
    """
    Uses Gemini to convert a narrative sentence into
    a rich, visually descriptive image prompt.
    """
    prompt = f"""
You are an expert storyboard artist.

Narrative sentence:
"{scene_text}"

Rewrite this as a vivid, visually descriptive image prompt.
Focus on:
- setting
- characters
- mood
- visual details

Do NOT explain anything.
Only output the image description.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    visual_prompt = response.text.strip()
    return f"{visual_prompt}, {STYLE}"
