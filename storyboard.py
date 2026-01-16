from segmenter import segment_story
from prompt_generator import generate_visual_prompt
from image_generator import generate_image
import os

HTML_TEMPLATE_START = """
<!DOCTYPE html>
<html>
<head>
    <title>Pitch Visualizer Storyboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            padding: 20px;
        }
        .panel {
            background: white;
            padding: 15px;
            margin-bottom: 30px;
            border-radius: 8px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        img {
            max-width: 100%;
            border-radius: 6px;
        }
        .caption {
            margin-top: 10px;
            font-size: 16px;
        }
    </style>
</head>
<body>
<h1>Visual Storyboard</h1>
"""

HTML_TEMPLATE_END = """
</body>
</html>
"""

def generate_storyboard(story_text):
    scenes = segment_story(story_text)

    html_content = HTML_TEMPLATE_START

    for idx, scene in enumerate(scenes, start=1):
        print(f"Processing scene {idx}...")

        prompt = generate_visual_prompt(scene)
        image_filename = f"scene_{idx}.png"
        image_path = generate_image(prompt, image_filename)

        html_content += f"""
        <div class="panel">
            <img src="{image_path}" alt="Scene {idx}">
            <div class="caption">{scene}</div>
        </div>
        """

    html_content += HTML_TEMPLATE_END

    with open("storyboard.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    print("Storyboard generated: storyboard.html")


if __name__ == "__main__":
    story = input("Enter your pitch story:\n")
    generate_storyboard(story)
