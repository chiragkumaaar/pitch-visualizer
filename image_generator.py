from openai import OpenAI
from config import OPENAI_API_KEY
import os
import requests

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_image(prompt, image_name):
    """
    Generates an image using DALL·E 3 and saves it locally
    by downloading from the returned image URL.
    """
    result = client.images.generate(
        model="dall-e-3",
        prompt=prompt,
        size="1024x1024"
    )

    image_url = result.data[0].url
    if not image_url:
        raise ValueError("No image URL returned from OpenAI")

    response = requests.get(image_url)
    response.raise_for_status()

    image_path = os.path.join("images", image_name)
    with open(image_path, "wb") as f:
        f.write(response.content)

    print(f"Image saved: {image_path}")
    return image_path
