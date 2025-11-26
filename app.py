import streamlit as st
import torch
from diffusers import StableDiffusionPipeline, DPMSolverMultistepScheduler
from PIL import Image
import os
import json
from datetime import datetime
import hashlib
from io import BytesIO

# Page configuration
st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="wide"
)

# Constants
OUTPUT_DIR = "generated_images"
METADATA_FILE = os.path.join(OUTPUT_DIR, "metadata.json")
MODEL_ID = "stable-diffusion-v1-5/stable-diffusion-v1-5"  # Alternative: "stabilityai/stable-diffusion-2-1-base"
# For more model options, see MODEL_OPTIONS.md

# Ensure output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Style presets for prompt engineering
STYLE_PRESETS = {
    "Photorealistic": "highly detailed, professional photography, 8K resolution, realistic lighting, sharp focus",
    "Artistic": "beautiful artwork, digital art, trending on artstation, highly detailed, artistic style",
    "Cartoon": "cartoon style, animated, colorful, playful, illustration",
    "Cinematic": "cinematic lighting, dramatic, epic composition, film still, volumetric lighting",
    "Oil Painting": "oil painting style, classical art, textured brushstrokes, artistic masterpiece",
    "Watercolor": "watercolor painting, soft colors, artistic, flowing, traditional art",
    "Sketch": "pencil sketch, hand-drawn, detailed linework, artistic drawing",
    "3D Render": "3D render, octane render, cinema 4D, professional 3D modeling, ray tracing"
}

# Negative prompt defaults
DEFAULT_NEGATIVE_PROMPT = "blurry, low quality, distorted, ugly, bad anatomy, bad proportions, duplicate, watermark, signature, text"

@st.cache_resource
def load_model(use_cpu=False):
    """Load the Stable Diffusion model with caching"""
    try:
        device = "cpu" if use_cpu else "cuda" if torch.cuda.is_available() else "cpu"
        dtype = torch.float32 if device == "cpu" else torch.float16
        
        with st.spinner(f"Loading model on {device.upper()}... This may take a few minutes on first run."):
            pipe = StableDiffusionPipeline.from_pretrained(
                MODEL_ID,
                torch_dtype=dtype,
                safety_checker=None,  # Disable for faster generation, enable in production
                requires_safety_checker=False
            )
            
            # Use DPM-Solver for faster generation
            pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
            pipe = pipe.to(device)
            
            # Enable memory optimizations
            if device == "cuda":
                pipe.enable_attention_slicing()
            
            st.success(f"✅ Model loaded successfully on {device.upper()}!")
            return pipe, device
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None, None

def enhance_prompt(base_prompt, style_preset):
    """Enhance prompt with style-specific additions"""
    if style_preset != "None":
        style_addition = STYLE_PRESETS.get(style_preset, "")
        return f"{base_prompt}, {style_addition}"
    return base_prompt

def add_watermark(image, text="AI Generated"):
    """Add a simple text watermark to the image"""
    from PIL import ImageDraw, ImageFont
    
    img_copy = image.copy()
    draw = ImageDraw.Draw(img_copy)
    
    # Use default font
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Position watermark at bottom right
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = img_copy.width - text_width - 10
    y = img_copy.height - text_height - 10
    
    # Draw semi-transparent background
    draw.rectangle([x-5, y-5, x+text_width+5, y+text_height+5], fill=(0, 0, 0, 128))
    draw.text((x, y), text, fill=(255, 255, 255, 200), font=font)
    
    return img_copy

def save_metadata(prompt, enhanced_prompt, negative_prompt, params, filenames):
    """Save generation metadata to JSON file"""
    metadata = {
        "timestamp": datetime.now().isoformat(),
        "original_prompt": prompt,
        "enhanced_prompt": enhanced_prompt,
        "negative_prompt": negative_prompt,
        "parameters": params,
        "filenames": filenames
    }
    
    # Load existing metadata
    if os.path.exists(METADATA_FILE):
        with open(METADATA_FILE, 'r') as f:
            all_metadata = json.load(f)
    else:
        all_metadata = []
    
    all_metadata.append(metadata)
    
    # Save updated metadata
    with open(METADATA_FILE, 'w') as f:
        json.dump(all_metadata, f, indent=2)

def generate_images(pipe, prompt, negative_prompt, num_images, num_steps, guidance_scale, seed, device):
    """Generate images based on prompt"""
    images = []
    
    # Set seed for reproducibility
    if seed != -1:
        generator = torch.Generator(device=device).manual_seed(seed)
    else:
        generator = None
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(num_images):
        status_text.text(f"Generating image {i+1}/{num_images}...")
        progress_bar.progress((i) / num_images)
        
        try:
            result = pipe(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=num_steps,
                guidance_scale=guidance_scale,
                generator=generator,
                height=512,
                width=512
            )
            images.append(result.images[0])
        except Exception as e:
            st.error(f"Error generating image {i+1}: {e}")
            continue
    
    progress_bar.progress(1.0)
    status_text.text("✅ Generation complete!")
    
    return images

# Main UI
st.title("🎨 AI-Powered Image Generator")
st.markdown("Generate stunning images from text descriptions using Stable Diffusion")

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Hardware selection
    use_cpu = st.checkbox("Force CPU Mode", value=False, 
                          help="Use CPU instead of GPU (slower but works without CUDA)")
    
    st.markdown("---")
    st.header("📊 Generation Parameters")
    
    num_images = st.slider("Number of Images", min_value=1, max_value=4, value=1,
                           help="More images take longer to generate")
    
    num_steps = st.slider("Inference Steps", min_value=10, max_value=100, value=30,
                          help="More steps = better quality but slower (20-50 recommended)")
    
    guidance_scale = st.slider("Guidance Scale", min_value=1.0, max_value=20.0, value=7.5, step=0.5,
                               help="Higher values follow prompt more closely (7-12 recommended)")
    
    seed = st.number_input("Seed (-1 for random)", min_value=-1, value=-1,
                           help="Use same seed for reproducible results")
    
    st.markdown("---")
    st.header("💾 Export Settings")
    
    export_format = st.selectbox("Export Format", ["PNG", "JPEG"])
    add_watermark_option = st.checkbox("Add AI Watermark", value=True)
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    This app uses **Stable Diffusion 2.1** to generate images from text.
    
    **Tips:**
    - Be specific and descriptive
    - Use style keywords
    - Experiment with negative prompts
    """)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("✏️ Prompt Input")
    
    # Main prompt
    prompt = st.text_area(
        "Describe the image you want to generate:",
        placeholder="e.g., A majestic lion standing on a cliff at sunset, golden hour lighting",
        height=100
    )
    
    # Style preset
    style_preset = st.selectbox(
        "Style Preset (optional):",
        ["None"] + list(STYLE_PRESETS.keys()),
        help="Automatically enhances your prompt with style-specific keywords"
    )
    
    # Advanced options
    with st.expander("🔧 Advanced Options"):
        use_negative_prompt = st.checkbox("Use Negative Prompt", value=True)
        
        if use_negative_prompt:
            negative_prompt = st.text_area(
                "Negative Prompt (what to avoid):",
                value=DEFAULT_NEGATIVE_PROMPT,
                help="Describe what you DON'T want in the image"
            )
        else:
            negative_prompt = ""
        
        show_enhanced = st.checkbox("Show Enhanced Prompt", value=False)

with col2:
    st.header("💡 Prompt Tips")
    st.markdown("""
    **Good prompts include:**
    - Subject (what)
    - Style (how it looks)
    - Lighting & mood
    - Composition details
    - Quality modifiers
    
    **Example:**
    *"A futuristic cyberpunk city at night, neon lights, rainy streets, cinematic lighting, highly detailed, 8K"*
    """)

# Generate button
st.markdown("---")
if st.button("🚀 Generate Images", type="primary", use_container_width=True):
    if not prompt:
        st.warning("⚠️ Please enter a prompt first!")
    else:
        # Load model
        pipe, device = load_model(use_cpu)
        
        if pipe is None:
            st.error("Failed to load model. Please check your setup.")
        else:
            # Enhance prompt
            enhanced_prompt = enhance_prompt(prompt, style_preset)
            
            if show_enhanced:
                st.info(f"**Enhanced Prompt:** {enhanced_prompt}")
            
            # Generate images
            st.markdown("### 🎨 Generating...")
            start_time = datetime.now()
            
            images = generate_images(
                pipe, 
                enhanced_prompt, 
                negative_prompt,
                num_images,
                num_steps,
                guidance_scale,
                seed,
                device
            )
            
            generation_time = (datetime.now() - start_time).total_seconds()
            
            if images:
                st.success(f"✅ Generated {len(images)} image(s) in {generation_time:.1f} seconds!")
                
                # Display and save images
                st.markdown("### 🖼️ Generated Images")
                
                cols = st.columns(min(len(images), 3))
                filenames = []
                
                for idx, img in enumerate(images):
                    # Add watermark if enabled
                    if add_watermark_option:
                        img_display = add_watermark(img)
                    else:
                        img_display = img
                    
                    # Display image
                    with cols[idx % 3]:
                        st.image(img_display, use_container_width=True)
                        
                        # Generate filename
                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        prompt_hash = hashlib.md5(prompt.encode()).hexdigest()[:8]
                        filename = f"img_{timestamp}_{prompt_hash}_{idx+1}.{export_format.lower()}"
                        filepath = os.path.join(OUTPUT_DIR, filename)
                        
                        # Save image
                        if export_format == "PNG":
                            img_display.save(filepath, "PNG")
                        else:
                            img_display.save(filepath, "JPEG", quality=95)
                        
                        filenames.append(filename)
                        
                        # Download button
                        buf = BytesIO()
                        img_display.save(buf, format=export_format)
                        st.download_button(
                            label=f"⬇️ Download",
                            data=buf.getvalue(),
                            file_name=filename,
                            mime=f"image/{export_format.lower()}"
                        )
                
                # Save metadata
                params = {
                    "num_images": num_images,
                    "num_steps": num_steps,
                    "guidance_scale": guidance_scale,
                    "seed": seed,
                    "style_preset": style_preset,
                    "generation_time": generation_time,
                    "device": device
                }
                save_metadata(prompt, enhanced_prompt, negative_prompt, params, filenames)
                
                st.info(f"💾 Images saved to `{OUTPUT_DIR}/` with metadata")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>⚠️ <strong>Responsible AI Use Guidelines:</strong></p>
    <p>• Do not generate harmful, illegal, or inappropriate content<br>
    • Respect copyright and intellectual property<br>
    • Generated images are marked as AI-created<br>
    • Use responsibly and ethically</p>
</div>
""", unsafe_allow_html=True)