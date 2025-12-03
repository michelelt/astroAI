import mimetypes
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

from PIL import Image, ImageDraw, ImageFont, ImageStat
import textwrap

load_dotenv()

def save_binary_file(file_name, data):
    with open(file_name, "wb") as f:
        f.write(data)
    print(f"File saved to: {file_name}")


def generate_image(prompt, output_path):
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    model = "gemini-2.5-flash-image-preview"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=prompt),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_modalities=["IMAGE"],  # qui va IMAGE, non il prompt
    )

    file_index = 0
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        if (
            chunk.candidates
            and chunk.candidates[0].content
            and chunk.candidates[0].content.parts
        ):
            part = chunk.candidates[0].content.parts[0]
            if part.inline_data and part.inline_data.data:
                file_name = f"generated_image_{file_index}"
                file_index += 1
                inline_data = part.inline_data
                data_buffer = inline_data.data
                file_extension = mimetypes.guess_extension(inline_data.mime_type)
                save_binary_file(output_path, data_buffer)
            elif chunk.text:
                print(chunk.text)



def create_instagram_post(bg_path: str, title: str, body: str, output_path: str = "final.png"):

    # Carica background e ridimensiona
    bg = Image.open(bg_path).convert("RGB")
    bg = bg.resize((1080, 1080))

    draw = ImageDraw.Draw(bg)

    # --- Determina colore del testo (contrasto automatico) ---
    stat = ImageStat.Stat(bg.convert("L"))
    brightness = stat.mean[0]  # media luminosità
    text_color = "black" if brightness > 128 else "white"

    title_font = ImageFont.truetype("./font/Arial Bold.ttf", 80)
    text_font = ImageFont.truetype("/font/Arial.ttf", 36)

    # Dimensioni immagine
    W, H = bg.size

    # --- Titolo ---
    bbox = draw.textbbox((0, 0), title, font=title_font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((W - w) / 2, 80), title, font=title_font, fill=text_color)

    # --- Corpo testo ---
    margin = 120
    lines = textwrap.wrap(body, width=40)

    # Altezza totale del blocco di testo
    line_heights = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=text_font)
        line_heights.append(bbox[3] - bbox[1])
    block_height = sum(line_heights) + (len(lines) - 1) * 10

    y_text = (H / 2) - (block_height / 2)

    for line, lh in zip(lines, line_heights):
        bbox = draw.textbbox((0, 0), line, font=text_font)
        w = bbox[2] - bbox[0]
        draw.text(((W - w) / 2, y_text), line, font=text_font, fill=text_color)
        y_text += lh + 10

    # Salva output
    bg.save(output_path)
    print(f"✅ Immagine salvata in {output_path} (testo {text_color})")
