# 📘 Pitch Visualizer – From Words to Storyboard
## 🧠 Project Overview

Pitch Visualizer is an AI-powered tool that transforms a short narrative into a visual storyboard.

### The system:  
Breaks a narrative into logical scenes   
Converts each scene into a rich, visual prompt using an LLM  
Generates an image for each scene  
Presents the result as a multi-panel HTML storyboard  

## ✨ Key Capabilities

Narrative Segmentation:  
Automatically splits input text into meaningful scenes  
LLM-based Prompt Engineering: Uses Gemini to create visually descriptive prompts  
Image Generation: Generates one image per scene using DALL·E 3  
Visual Consistency: Maintains a coherent art style across all storyboard panels  
Storyboard Output: Produces a single HTML file with ordered images and captions  

## 🏗️ System Architecture

User Narrative Text<br>
↓<br>
Sentence Segmentation (NLTK)<br>
↓<br>
Prompt Refinement (Gemini LLM)<br>
↓<br>
Image Generation (DALL·E 3)<br>
↓<br>
HTML Storyboard Output<br>

## ⚙️ Setup Instructions
### 1️⃣ Clone the Repository  
git clone https://github.com/chiragkumaaar/pitch-visualizer.git   
cd pitch-visualizer

### 2️⃣ Create and Activate Virtual Environment  
python -m venv venv  
venv\Scripts\activate   # Windows

### 3️⃣ Install Dependencies  
pip install -r requirements.txt

### 4️⃣ API Key Setup

Create a file named .env in the project root:  
OPENAI_API_KEY=your_openai_api_key_here  
GEMINI_API_KEY=your_gemini_api_key_here  

⚠️ Do NOT commit .env to GitHub

## ▶️ How to Run the Project

Run the main pipeline:  
python storyboard.py

When prompted, paste a short narrative (3–5 sentences). Example:  
Our sales team was struggling with slow customer engagement and declining conversions.
After implementing our AI-powered assistant, they automated follow-ups and gained better insights.
Within a few months, response times improved and overall revenue increased.

## 📄 Output

After execution:  
Images are generated inside the images/ folder  
A file named storyboard.html is created in the project root  
Open storyboard.html in any browser to view the visual storyboard.  


## 🎨 Prompt Engineering Methodology
### Why Gemini for Prompt Refinement?

Gemini is used as a prompt refiner, not an image generator.
Its role is to transform plain narrative sentences into visually rich descriptions suitable for image generation.

### Prompt Strategy

For each scene:
The LLM is instructed to focus on:  
Setting  
Characters  
Mood  
Visual details  
Explanations are explicitly disallowed  
A fixed style descriptor is appended to ensure visual consistency  

Visual Consistency  

A shared style string is added to every prompt:
digital illustration, cinematic lighting, professional corporate style,
clean composition, high quality, modern aesthetic

This ensures all images feel like part of the same storyboard.

## Design Choices & Rationale

| Design Decision | Choice Made | Rationale |
|----------------|------------|-----------|
| Programming Language | Python | Simple, readable, and well-supported for AI workflows |
| Narrative Segmentation | Sentence-level (NLTK) | Explicitly allowed by the challenge and easy to explain |
| Prompt Refinement | Gemini LLM | Generates richer, visually descriptive prompts |
| Image Generation | DALL·E 3 | Reliable text-to-image model with high-quality output |
| Visual Consistency | Fixed style descriptor | Ensures a coherent look across storyboard panels |
| Output Format | HTML | Lightweight, portable, and easy to view without a server |
| Architecture | Modular pipeline | Allows components to be swapped independently |
| API Key Management | Environment variables | Prevents secret leakage and is GitHub-safe |

## 🏁 Conclusion

Pitch Visualizer demonstrates a practical multimodal AI pipeline that bridges text, language models, and image generation to automate visual storytelling.
