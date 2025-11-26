# 📸 Example Prompts and Usage Guide

This document provides tested example prompts and expected results to help you get started with the AI Image Generator.

## 🎨 Basic Examples

### Example 1: Landscape Photography
**Prompt:**
```
A serene mountain lake at sunrise, mist over water, pine trees in foreground, 
snow-capped peaks in background, golden hour lighting, professional landscape 
photography, highly detailed, 8K
```

**Parameters:**
- Style Preset: Photorealistic
- Inference Steps: 30
- Guidance Scale: 7.5
- Negative Prompt: "blurry, low quality, oversaturated"

**Expected Result:** Realistic landscape with natural lighting and detailed textures

---

### Example 2: Portrait Art
**Prompt:**
```
Portrait of a wise old wizard with a long white beard, magical glowing eyes, 
wearing a purple robe with gold embroidery, mystical atmosphere, 
fantasy art style, highly detailed
```

**Parameters:**
- Style Preset: Artistic
- Inference Steps: 40
- Guidance Scale: 8.0
- Negative Prompt: "cartoon, bad anatomy, distorted face"

**Expected Result:** Detailed fantasy character portrait with magical elements

---

### Example 3: Architecture
**Prompt:**
```
Modern minimalist house with large glass windows, surrounded by nature, 
sunset lighting, architectural photography, clean lines, contemporary design, 
professional real estate photo, 4K
```

**Parameters:**
- Style Preset: Photorealistic
- Inference Steps: 35
- Guidance Scale: 7.0

**Expected Result:** Clean architectural visualization

---

### Example 4: Sci-Fi Scene
**Prompt:**
```
Futuristic cyberpunk city street at night, neon signs in Japanese characters, 
rain-soaked streets reflecting lights, flying cars in the background, 
cinematic lighting, blade runner aesthetic, highly detailed
```

**Parameters:**
- Style Preset: Cinematic
- Inference Steps: 45
- Guidance Scale: 9.0
- Negative Prompt: "bright daylight, clean streets, low detail"

**Expected Result:** Atmospheric sci-fi cityscape with moody lighting

---

## 🎭 Advanced Examples

### Example 5: Double Exposure Effect
**Prompt:**
```
Double exposure of a woman's silhouette filled with a forest landscape, 
ethereal and dreamy, artistic photography, soft colors, mystical atmosphere, 
award-winning composition
```

**Parameters:**
- Style Preset: Artistic
- Inference Steps: 40
- Guidance Scale: 8.5

---

### Example 6: Food Photography
**Prompt:**
```
Gourmet chocolate cake slice on white plate, fresh berries, mint garnish, 
professional food photography, dramatic side lighting, shallow depth of field, 
restaurant quality, highly detailed, 4K
```

**Parameters:**
- Style Preset: Photorealistic
- Inference Steps: 30
- Guidance Scale: 7.0

---

### Example 7: Abstract Art
**Prompt:**
```
Abstract geometric shapes floating in space, vibrant colors, purple and gold 
color scheme, smooth gradients, modern digital art, 3D rendering, 
trending on artstation
```

**Parameters:**
- Style Preset: 3D Render
- Inference Steps: 35
- Guidance Scale: 7.5

---

### Example 8: Wildlife Photography
**Prompt:**
```
Close-up portrait of a majestic tiger, intense eye contact, dramatic lighting, 
professional wildlife photography, National Geographic style, sharp focus, 
natural habitat background blur, highly detailed fur texture
```

**Parameters:**
- Style Preset: Photorealistic
- Inference Steps: 40
- Guidance Scale: 7.5
- Negative Prompt: "zoo, cage, artificial, cartoon"

---

## 🖼️ Style-Specific Examples

### Cartoon Style
**Prompt:**
```
A cute baby dragon learning to fly, colorful scales, big expressive eyes, 
cheerful expression, floating in clouds, whimsical children's book illustration, 
vibrant colors, playful atmosphere
```

**Parameters:**
- Style Preset: Cartoon
- Inference Steps: 30
- Guidance Scale: 7.0

---

### Oil Painting Style
**Prompt:**
```
A vase of sunflowers on a wooden table, impressionist oil painting style, 
thick brushstrokes, warm color palette, natural window lighting, 
classical still life composition, artistic masterpiece
```

**Parameters:**
- Style Preset: Oil Painting
- Inference Steps: 40
- Guidance Scale: 8.0

---

### Watercolor Style
**Prompt:**
```
A peaceful Japanese garden with cherry blossoms, koi pond, stone bridge, 
watercolor painting style, soft pastel colors, flowing brush strokes, 
delicate and serene, traditional Asian art
```

**Parameters:**
- Style Preset: Watercolor
- Inference Steps: 35
- Guidance Scale: 7.5

---

## 🔥 Pro Tips

### Tip 1: Layered Descriptions
Build your prompt in layers:
1. **Subject:** "A medieval knight"
2. **Action/Pose:** "standing on a battlefield"
3. **Environment:** "at sunset with smoke in the background"
4. **Style:** "cinematic lighting, epic composition"
5. **Quality:** "highly detailed, 8K, photorealistic"

### Tip 2: Use References
Mention art styles or artists:
- "in the style of Studio Ghibli"
- "Van Gogh style brushwork"
- "trending on ArtStation"
- "Unreal Engine rendering"

### Tip 3: Lighting is Key
Specify lighting for better results:
- "golden hour lighting"
- "dramatic side lighting"
- "soft diffused light"
- "volumetric rays"
- "rim lighting"

### Tip 4: Negative Prompts Matter
Always exclude what you don't want:
- Common exclusions: "blurry, low quality, distorted"
- For portraits: "bad anatomy, deformed hands, extra fingers"
- For photos: "oversaturated, HDR, artificial"

### Tip 5: Iterate with Seeds
Once you get a good result:
1. Note the seed number
2. Use the same seed
3. Modify only the prompt slightly
4. Maintain consistent composition

---

## 🎯 Common Use Cases

### Use Case 1: Concept Art for Stories
Create visual references for your creative writing:
```
A mystical library with floating books, towering shelves reaching into darkness, 
magical glowing orbs providing light, ancient atmosphere, fantasy concept art, 
highly detailed
```

### Use Case 2: Product Mockups
Generate product visualization concepts:
```
Sleek modern smartwatch on wooden desk, minimalist design, metallic finish, 
product photography, studio lighting, white background, commercial quality, 4K
```

### Use Case 3: Social Media Content
Create eye-catching graphics:
```
Inspirational quote background, abstract watercolor textures, soft pink and 
blue colors, dreamy atmosphere, elegant and calming, perfect for Instagram post
```

### Use Case 4: Game Assets Concept
Visualize game elements:
```
Medieval fantasy sword with glowing runes, ornate handle, magical energy 
emanating, item icon for RPG game, detailed illustration, isolated on 
dark background
```

---

## ⚠️ What NOT to Do

### ❌ Avoid These Common Mistakes

**1. Too Vague:**
```
Bad: "a picture of a cat"
Good: "A fluffy orange tabby cat sitting on a windowsill, natural sunlight, 
      photorealistic, highly detailed fur texture"
```

**2. Conflicting Instructions:**
```
Bad: "photorealistic cartoon style"  # These conflict
Good: Choose one style and stick with it
```

**3. Too Many Concepts:**
```
Bad: "A knight fighting a dragon while a wizard casts spells and a castle 
      burns and knights charge and..."
Good: Focus on 1-2 main subjects maximum
```

**4. Unrealistic Expectations:**
```
Bad: "Perfect photorealistic image of specific person X"
Good: "Portrait of a person with specific features [describe features]"
```

---

## 📊 Parameter Guidelines by Use Case

### Quick Drafts
- Inference Steps: 15-20
- Guidance Scale: 6-7
- For rapid iteration

### Standard Quality
- Inference Steps: 25-35
- Guidance Scale: 7-8.5
- Balanced quality/speed

### High Quality Finals
- Inference Steps: 40-50
- Guidance Scale: 7.5-9
- Best possible results

### Experimental/Creative
- Inference Steps: 30
- Guidance Scale: 5-6
- More artistic freedom

---

## 🔄 Iterative Refinement Process

### Step-by-Step Refinement Example

**Version 1 (Initial):**
```
Prompt: "a forest"
Result: Generic, unclear forest scene
```

**Version 2 (Add Details):**
```
Prompt: "a misty forest at dawn, sunlight filtering through trees"
Result: Better atmosphere, but lacks focus
```

**Version 3 (Add Style):**
```
Prompt: "a misty forest at dawn, sunlight filtering through trees, 
        mystical atmosphere, fantasy landscape"
Result: More artistic, better mood
```

**Version 4 (Quality Modifiers):**
```
Prompt: "a misty forest at dawn, golden sunlight filtering through ancient trees, 
        mystical atmosphere, fantasy landscape, highly detailed, volumetric lighting, 
        trending on artstation, 8K"
Result: High-quality final image
```

**Version 5 (Add Negative Prompt):**
```
Prompt: [same as above]
Negative: "dark, gloomy, dead trees, low quality, blurry"
Result: Refined to match exact vision
```

---

## 🎓 Learning Path

### Beginner (Week 1-2)
1. Try all example prompts above
2. Experiment with style presets
3. Learn basic prompt structure
4. Understand guidance scale effects

### Intermediate (Week 3-4)
1. Master negative prompts
2. Explore different art styles
3. Learn composition techniques
4. Experiment with seeds

### Advanced (Week 5+)
1. Fine-tune parameters for specific results
2. Combine multiple techniques
3. Develop personal prompt templates
4. Create consistent visual themes

---

## 📝 Prompt Template Library

### Template 1: Character Portrait
```
[Character description], [emotion/expression], [clothing/accessories], 
[background], [lighting], [art style], highly detailed, [quality modifiers]
```

### Template 2: Landscape
```
[Location] at [time of day], [weather conditions], [specific elements], 
[mood/atmosphere], [photography style], highly detailed, [quality modifiers]
```

### Template 3: Product Shot
```
[Product description] on [surface], [angle/composition], [lighting type], 
[background], professional [type] photography, [quality modifiers]
```

### Template 4: Abstract Art
```
[Main elements], [color scheme], [mood/feeling], [art movement], 
[rendering style], trending on artstation, [quality modifiers]
```

---

## 💡 Inspiration Sources

- **ArtStation:** Browse trending artwork for style ideas
- **Unsplash:** Study composition in professional photography
- **Pinterest:** Collect reference images for your prompts
- **Photography Books:** Learn about lighting and composition

---

## 🎬 Before You Start

1. **Experiment freely** - Don't be afraid to try unusual combinations
2. **Save successful prompts** - Keep a personal library
3. **Study the results** - Learn what works and what doesn't
4. **Iterate gradually** - Make small changes between generations
5. **Have fun** - Creativity is the goal!

---

**Happy Creating! 🎨**