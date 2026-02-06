#!/usr/bin/env python3
"""
Working Image Generator - Stable Diffusion
Task 02: Image Generation with Pre-trained Models
Optimized for ASUS TUF A16 (RTX 4050)
"""

import torch
from diffusers import StableDiffusionPipeline
from PIL import Image
import argparse
from pathlib import Path
import time
import os

print("🚀 Working Image Generator - Stable Diffusion")
print("💻 Optimized for ASUS TUF A16 (RTX 4050)")

# Avoid Flax issues
os.environ["DISABLE_FLAX"] = "1"


class WorkingImageGenerator:
    def __init__(self):
        # Use NVIDIA GPU (CUDA) if available, otherwise CPU
        if torch.cuda.is_available():
            self.device = "cuda"
            self.dtype = torch.float16  # Faster on RTX GPUs
            gpu_name = torch.cuda.get_device_name(0)
            print(f"🚀 Using NVIDIA GPU: {gpu_name}")
        else:
            self.device = "cpu"
            self.dtype = torch.float32
            print("💻 Using: CPU")

        self.pipe = None

    def load_model(self):
        """Load Stable Diffusion model"""
        try:
            print("📥 Loading model...")

            model_id = "runwayml/stable-diffusion-v1-5"

            self.pipe = StableDiffusionPipeline.from_pretrained(
                model_id,
                torch_dtype=self.dtype,
                safety_checker=None,
                requires_safety_checker=False
            )

            self.pipe = self.pipe.to(self.device)

            # Memory optimizations
            self.pipe.enable_attention_slicing()

            # if self.device == "cuda":
            #     self.pipe.enable_xformers_memory_efficient_attention()
            #     print("⚡ Enabled xFormers (GPU acceleration)")

            print("✅ Model loaded successfully!")
            return True

        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False

    def generate_images(self, prompt, num_images=1, output_dir="generated_images", negative_prompt=""):
        """Generate images from text prompt"""
        if self.pipe is None:
            print("❌ Model not loaded")
            return None

        print(f"🎨 Generating {num_images} image(s) for: '{prompt}'")
        if negative_prompt:
            print(f"   Negative prompt: '{negative_prompt}'")
        start_time = time.time()

        try:
            Path(output_dir).mkdir(exist_ok=True)

            filenames = []

            for i in range(num_images):
                print(f"   Generating image {i+1}/{num_images}...")

                with torch.no_grad():
                    result = self.pipe(
                        prompt=prompt,
                        negative_prompt=negative_prompt,
                        num_inference_steps=50,
                        guidance_scale=7.5,
                        height=512,
                        width=512
                    )

                image = result.images[0]

                clean_prompt = "".join(
                    c for c in prompt if c.isalnum() or c in (" ", "-", "_")
                ).strip().replace(" ", "_")[:30]

                filename = f"{clean_prompt}_{i+1}.png"
                filepath = f"{output_dir}/{filename}"
                image.save(filepath)
                filenames.append(filename)
                print(f"💾 Saved: {filepath}")

            total_time = time.time() - start_time
            print(f"✅ Generated {len(filenames)} image(s) in {total_time:.1f}s")
            return filenames

        except Exception as e:
            print(f"❌ Error during generation: {e}")
            return None


def main():
    parser = argparse.ArgumentParser(description="Generate images from text")
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt")
    parser.add_argument("--num-images", type=int, default=1, help="Number of images")
    parser.add_argument("--output-dir", type=str, default="generated_images", help="Output directory")

    args = parser.parse_args()

    generator = WorkingImageGenerator()

    if generator.load_model():
        images = generator.generate_images(
            prompt=args.prompt,
            num_images=args.num_images,
            output_dir=args.output_dir
        )

        if images:
            print(f"\n🎉 Success! Generated {len(images)} image(s)")
            try:
                images[0].show()
            except:
                print("💡 Check the output directory for your images!")
        else:
            print("❌ Image generation failed")
    else:
        print("❌ Model initialization failed")


if __name__ == "__main__":
    main()
