# 🎨 AI-Powered Image Generator

A text-to-image generation system using Stable Diffusion 2.1 that converts textual descriptions into high-quality images. Built with Python, PyTorch, and Streamlit.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

## 📋 Project Overview

This project implements a complete text-to-image generation pipeline with:
- **Stable Diffusion v1.5** for high-quality image generation
- Interactive web interface built with **Streamlit**
- Advanced prompt engineering with style presets
- Negative prompts for better control
- Metadata tracking and batch generation
- GPU and CPU support
- Ethical AI features (watermarking, content guidelines)

### Architecture

```
User Input (Text Prompt)
    ↓
Prompt Enhancement (Style Presets)
    ↓
Stable Diffusion Model
    ↓
Image Generation Pipeline
    ↓
Post-processing (Watermark)
    ↓
Save & Export (PNG/JPEG + Metadata)
```

## 🚀 Features

### Core Features
- ✅ Text-to-image generation with Stable Diffusion 1.5
- ✅ Multiple images per prompt (batch generation)
- ✅ Style presets (Photorealistic, Artistic, Cinematic, etc.)
- ✅ Negative prompts to exclude unwanted elements
- ✅ Adjustable generation parameters (steps, guidance scale, seed)
- ✅ Real-time progress tracking
- ✅ GPU and CPU support with automatic detection

### UI Features
- ✅ Clean, intuitive Streamlit interface
- ✅ Live parameter adjustment
- ✅ Image preview and download
- ✅ Generation history with metadata

### Quality & Ethics
- ✅ Prompt engineering for enhanced quality
- ✅ AI watermarking on generated images
- ✅ Metadata storage (prompts, parameters, timestamps)
- ✅ Responsible use guidelines
- ✅ Multiple export formats (PNG, JPEG)

## 💻 Hardware Requirements

### Minimum Requirements (CPU Mode)
- **CPU:** Modern multi-core processor (Intel i5/AMD Ryzen 5 or better)
- **RAM:** 16GB minimum
- **Storage:** 8GB free space
- **Generation Time:** 5-10 minutes per image

### Recommended Requirements (GPU Mode)
- **GPU:** NVIDIA GPU with 8GB+ VRAM
  - RTX 3060 (12GB) - Good
  - RTX 3070/3080 - Excellent
  - RTX 4070/4080 - Optimal
- **CPU:** Modern multi-core processor
- **RAM:** 16GB minimum
- **Storage:** 8GB free space
- **Generation Time:** 10-30 seconds per image

### Optimal Setup
- **GPU:** NVIDIA RTX 4090 or A100
- **VRAM:** 24GB+
- **RAM:** 32GB+
- **Generation Time:** 5-15 seconds per image

## 📦 Installation

### 1. Prerequisites

**Python 3.8+** is required. Check your version:
```bash
python --version
```

**For GPU support (NVIDIA only):**
- Install [CUDA Toolkit 11.8+](https://developer.nvidia.com/cuda-downloads)
- Verify CUDA installation: `nvcc --version`

### 2. Clone Repository

```bash
git clone https://github.com/yourusername/ai-image-generator.git
cd ai-image-generator
```

### 3. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

**For GPU (CUDA):**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
pip install -r requirements.txt
```

**For CPU only:**
```bash
pip install torch torchvision
pip install -r requirements.txt
```

### 5. First Run (Model Download)

On first run, the model (~5GB) will be automatically downloaded:

```bash
streamlit run app.py
```

The model downloads to: `~/.cache/huggingface/hub/`

## 🎯 Usage Instructions

### Starting the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Basic Workflow

1. **Enter Prompt:** Describe the image you want
   ```
   Example: "A majestic mountain landscape at sunset, golden hour lighting"
   ```

2. **Choose Style Preset (Optional):**
   - Photorealistic
   - Artistic
   - Cinematic
   - Cartoon
   - Oil Painting
   - And more...

3. **Adjust Parameters:**
   - Number of images: 1-4
   - Inference steps: 20-50 recommended
   - Guidance scale: 7-12 recommended
   - Seed: -1 for random, or set for reproducibility

4. **Add Negative Prompt (Optional):**
   ```
   Example: "blurry, low quality, distorted, bad anatomy"
   ```

5. **Click Generate** and wait for results!

6. **Download Images:** Each image has a download button

### Example Prompts

#### Photorealistic
```
A professional portrait of a woman in a business suit, 
natural lighting, bokeh background, 50mm lens, 8K, 
highly detailed
```

#### Artistic
```
A mystical forest with glowing mushrooms, magical atmosphere,
fantasy art style, trending on artstation, highly detailed
```

#### Cinematic
```
A futuristic cyberpunk city at night, neon lights reflecting 
on wet streets, cinematic lighting, blade runner style, 
volumetric fog
```

#### Cartoon
```
A cute baby dragon playing with butterflies in a meadow,
cartoon style, colorful, whimsical, pixar quality animation
```

## 🛠️ Technology Stack

### Core Technologies
- **Model:** Stable Diffusion 2.1 (stabilityai/stable-diffusion-2-1)
- **Framework:** PyTorch 2.0+
- **Diffusion Library:** HuggingFace Diffusers
- **Scheduler:** DPM-Solver++ (for faster generation)

### Supporting Libraries
- **transformers:** For CLIP text encoder
- **accelerate:** For optimized model loading
- **Pillow:** Image processing and watermarking
- **Streamlit:** Web interface

### Model Details
- **Architecture:** Latent Diffusion Model
- **Resolution:** 512x512 (can be adjusted)
- **Text Encoder:** CLIP ViT-L/14
- **Parameters:** ~860M
- **Training Data:** LAION-5B (filtered subset)
- **Note:** See MODEL_OPTIONS.md for alternative models

## 🎨 Prompt Engineering Tips

### Structure of a Good Prompt

```
[Subject] + [Action/Setting] + [Style] + [Quality Modifiers]
```

### Quality Modifiers
- `highly detailed`
- `8K resolution`
- `professional photography`
- `sharp focus`
- `trending on artstation`
- `award winning`

### Lighting Keywords
- `golden hour lighting`
- `volumetric lighting`
- `dramatic lighting`
- `soft diffused light`
- `rim lighting`

### Style Keywords
- `cinematic`
- `photorealistic`
- `digital art`
- `oil painting`
- `concept art`

### Negative Prompts (What to Avoid)
```
blurry, low quality, distorted, ugly, bad anatomy, 
bad proportions, duplicate, watermark, signature, 
text, cropped, out of frame
```

## 📊 Parameters Explained

### Inference Steps (num_steps)
- **Range:** 10-100
- **Recommended:** 20-50
- **Effect:** More steps = better quality but slower
- **Sweet spot:** 30 steps for balanced quality/speed

### Guidance Scale
- **Range:** 1.0-20.0
- **Recommended:** 7.0-12.0
- **Effect:** How closely the image follows the prompt
- **Lower:** More creative but may drift from prompt
- **Higher:** Strict adherence but may oversaturate

### Seed
- **-1:** Random seed (different result each time)
- **Fixed number:** Reproducible results
- **Use case:** Set seed to iterate on same composition

### Number of Images
- **Range:** 1-4 (configurable)
- **Memory:** Each image uses ~2GB VRAM
- **Speed:** Linear scaling (2x images = 2x time)

## 📁 Project Structure

```
ai-image-generator/
│
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── generated_images/           # Output directory
│   ├── metadata.json          # Generation history
│   └── img_*.png/jpg          # Generated images
│
├── models/                     # Model cache (auto-created)
│   └── (Hugging Face cache)
```

## 🔒 Ethical AI Guidelines

### Responsible Use Policy

**DO:**
- ✅ Create original artistic content
- ✅ Use for educational and research purposes
- ✅ Experiment with creative ideas
- ✅ Credit AI-generated content appropriately

**DON'T:**
- ❌ Generate harmful, violent, or illegal content
- ❌ Create deepfakes or misleading media
- ❌ Violate copyright or intellectual property
- ❌ Generate content of real people without consent
- ❌ Use for malicious purposes

### Built-in Safety Features

1. **Watermarking:** All images marked as "AI Generated"
2. **Metadata Tracking:** Full generation history stored
3. **Content Guidelines:** Clear usage policy displayed
4. **Open Source:** Transparent, auditable code

### Content Filtering

The application includes guidelines for appropriate use. Users are responsible for:
- Reviewing generated content
- Complying with local laws and regulations
- Respecting ethical boundaries

## ⚠️ Limitations

### Technical Limitations
1. **Resolution:** Default 512x512 (can be increased with more VRAM)
2. **Generation Time:** 10s-10min depending on hardware
3. **Memory:** Requires significant RAM/VRAM
4. **Model Size:** ~5GB download required

### Model Limitations
1. **Text Rendering:** Poor at generating readable text
2. **Complex Scenes:** May struggle with very complex compositions
3. **Anatomy:** Sometimes produces anatomical errors
4. **Fine Details:** Small details may be inconsistent
5. **Faces:** May generate unrealistic faces occasionally

### Hardware Constraints
- **CPU Mode:** Very slow (5-10 minutes per image)
- **Low VRAM:** May cause out-of-memory errors
- **No GPU:** Limited to lower resolution/fewer steps

## 🚀 Future Improvements

### Planned Features
1. **Advanced Models:**
   - Support for SDXL (higher resolution)
   - Multiple model selection
   - LoRA fine-tuning integration

2. **Enhanced Features:**
   - Image-to-image generation
   - Inpainting and outpainting
   - ControlNet integration for pose control
   - Upscaling with Real-ESRGAN

3. **UI Improvements:**
   - Gallery view with filtering
   - Batch processing queue
   - Prompt history and favorites
   - Advanced parameter presets

4. **Performance:**
   - Model quantization for faster inference
   - Multi-GPU support
   - Optimized scheduling algorithms

5. **Quality:**
   - Fine-tuning on custom datasets
   - Style transfer features
   - Better prompt templates

## 🐛 Troubleshooting

### Common Issues

**1. CUDA Out of Memory**
```
Solution:
- Reduce number of images
- Lower resolution (add height=384, width=384)
- Enable attention slicing (already enabled)
- Use CPU mode
```

**2. Model Download Fails**
```
Solution:
- Check internet connection
- Manually download: huggingface-cli download stabilityai/stable-diffusion-2-1
- Check disk space (need 10GB+)
```

**3. Slow Generation on GPU**
```
Solution:
- Update GPU drivers
- Check CUDA installation
- Reduce inference steps
- Enable xformers (pip install xformers)
```

**4. Import Errors**
```
Solution:
- Reinstall dependencies: pip install -r requirements.txt --force-reinstall
- Check Python version (3.8+)
- Use virtual environment
```

**5. Low Quality Images**
```
Solution:
- Increase inference steps (30-50)
- Adjust guidance scale (7-12)
- Use better prompts with details
- Add quality keywords
```

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

### Model License
Stable Diffusion v1.5 is released under [CreativeML Open RAIL-M License](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5/blob/main/LICENSE.txt)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🙏 Acknowledgments

- **Stability AI** for Stable Diffusion
- **Hugging Face** for the Diffusers library
- **Streamlit** for the web framework
- Open-source AI community

## 📚 Additional Resources

### Learning Materials
- [Stable Diffusion Paper](https://arxiv.org/abs/2112.10752)
- [High-Resolution Image Synthesis with LDMs](https://arxiv.org/abs/2112.10752)
- [Diffusion Models Explained](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/)

### Documentation
- [Diffusers Documentation](https://huggingface.co/docs/diffusers)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [Streamlit Documentation](https://docs.streamlit.io/)
