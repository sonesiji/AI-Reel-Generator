import os
import requests
from django.conf import settings
from pathlib import Path
from typing import Optional
import time


class ImageGeneratorService:
    """Service for generating images using FREE APIs"""
    
    def __init__(self):
        self.media_root = Path(settings.MEDIA_ROOT)
        self.images_dir = self.media_root / 'images'
        self.images_dir.mkdir(parents=True, exist_ok=True)
        self.hf_api_key = settings.HUGGINGFACE_API_KEY if hasattr(settings, 'HUGGINGFACE_API_KEY') else None
    
    def generate_image(self, prompt: str, scene_id: int) -> str:
        """
        Generate an image based on the prompt using FREE services.
        
        Args:
            prompt: The visual description for image generation
            scene_id: The scene ID for naming the file
            
        Returns:
            Relative path to the saved image
        """
        try:
            if self.hf_api_key:
                # Try Hugging Face's free Stable Diffusion API
                return self._generate_with_huggingface(prompt, scene_id)
            else:
                # Use Unsplash free stock photos (no API key needed)
                return self._generate_with_unsplash(prompt, scene_id)
        except Exception as e:
            print(f"Error generating image: {str(e)}")
            return self._create_placeholder_image(prompt, scene_id)
    
    def _generate_with_huggingface(self, prompt: str, scene_id: int) -> str:
        """Generate image using Hugging Face's free Stable Diffusion API"""
        # Try multiple free image generation models
        models = [
            "stabilityai/stable-diffusion-xl-base-1.0",
            "runwayml/stable-diffusion-v1-5",
            "CompVis/stable-diffusion-v1-4",
            "prompthero/openjourney-v4"
        ]
        
        enhanced_prompt = self._enhance_prompt(prompt)
        
        for model in models:
            try:
                API_URL = f"https://api-inference.huggingface.co/models/{model}"
                headers = {"Authorization": f"Bearer {self.hf_api_key}"}
                
                response = requests.post(
                    API_URL,
                    headers=headers,
                    json={"inputs": enhanced_prompt},
                    timeout=90
                )
                
                if response.status_code == 200:
                    # Save the image
                    filename = f"scene_{scene_id}_{int(time.time())}.png"
                    filepath = self.images_dir / filename
                    
                    with open(filepath, 'wb') as f:
                        f.write(response.content)
                    
                    print(f"✓ Generated image with {model}")
                    return f"images/{filename}"
                elif response.status_code == 503:
                    # Model is loading, try next one
                    print(f"Model {model} is loading, trying next...")
                    continue
                else:
                    print(f"Model {model} returned {response.status_code}")
                    continue
            except Exception as e:
                print(f"Model {model} failed: {e}")
                continue
        
        # If all HF models fail, try Unsplash
        print("All HF models failed, falling back to Unsplash...")
        return self._generate_with_unsplash(prompt, scene_id)
    
    def _generate_with_unsplash(self, prompt: str, scene_id: int) -> str:
        """Get free stock photos from Unsplash (no API key needed for basic use)"""
        # Extract keywords from prompt
        keywords = self._extract_keywords(prompt)
        search_query = "+".join(keywords[:3]) if keywords else "landscape"
        
        # Try multiple free image sources
        sources = [
            f"https://source.unsplash.com/1792x1024/?{search_query}",
            f"https://source.unsplash.com/1792x1024/?nature,landscape",
            f"https://picsum.photos/1792/1024",
            f"https://loremflickr.com/1792/1024/{search_query}",
        ]
        
        for source_url in sources:
            try:
                print(f"Trying: {source_url}")
                response = requests.get(
                    source_url, 
                    timeout=30, 
                    allow_redirects=True,
                    headers={'User-Agent': 'Mozilla/5.0'}
                )
                
                if response.status_code == 200 and len(response.content) > 5000:
                    # Verify it's a valid image
                    from PIL import Image
                    from io import BytesIO
                    
                    try:
                        img = Image.open(BytesIO(response.content))
                        img.verify()
                        
                        # Save the image
                        filename = f"scene_{scene_id}_{int(time.time())}.jpg"
                        filepath = self.images_dir / filename
                        
                        with open(filepath, 'wb') as f:
                            f.write(response.content)
                        
                        print(f"[OK] Downloaded image: {filename}")
                        return f"images/{filename}"
                    except Exception as e:
                        print(f"Invalid image from {source_url}: {e}")
                        continue
                else:
                    print(f"Bad response: {response.status_code}, size: {len(response.content)}")
            except Exception as e:
                print(f"Source {source_url} failed: {e}")
                continue
        
        # Fallback to placeholder
        print("All image sources failed, creating placeholder...")
        return self._create_placeholder_image(prompt, scene_id)
    
    def _extract_keywords(self, prompt: str) -> list:
        """Extract relevant keywords from prompt for image search"""
        # Common words to ignore
        stop_words = {'a', 'an', 'the', 'with', 'of', 'in', 'on', 'at', 'to', 'for', 
                     'and', 'or', 'but', 'is', 'are', 'was', 'were', 'been', 'be',
                     'cinematic', 'high', 'quality', 'detailed', 'composition'}
        
        # Extract words
        words = prompt.lower().replace(',', ' ').split()
        keywords = [w for w in words if w not in stop_words and len(w) > 3]
        
        return keywords[:5] if keywords else ['landscape', 'nature']
    
    def _enhance_prompt(self, prompt: str) -> str:
        """Enhance the prompt for better image generation"""
        # Add quality and style modifiers if not present
        enhancements = []
        
        if 'cinematic' not in prompt.lower():
            enhancements.append('cinematic composition')
        if 'high quality' not in prompt.lower() and 'quality' not in prompt.lower():
            enhancements.append('high quality')
        if 'detailed' not in prompt.lower():
            enhancements.append('detailed')
        
        if enhancements:
            prompt = f"{prompt}, {', '.join(enhancements)}"
        
        return prompt
    
    def _download_image(self, url: str, scene_id: int) -> str:
        """Download image from URL and save it"""
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            # Create filename
            filename = f"scene_{scene_id}_{int(time.time())}.png"
            filepath = self.images_dir / filename
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            # Return relative path
            return f"images/{filename}"
            
        except Exception as e:
            raise Exception(f"Error downloading image: {str(e)}")
    
    def _create_placeholder_image(self, prompt: str, scene_id: int) -> str:
        """Create a placeholder image if generation fails"""
        try:
            from PIL import Image, ImageDraw, ImageFont
            
            # Create a simple colored image with text
            width, height = 1792, 1024
            
            # Choose color based on prompt keywords
            colors = {
                'night': (25, 25, 60),
                'day': (135, 206, 235),
                'forest': (34, 139, 34),
                'ocean': (0, 105, 148),
                'space': (10, 10, 30),
                'city': (70, 70, 90),
                'sunset': (255, 140, 0),
                'mountain': (139, 137, 137),
            }
            
            bg_color = (70, 130, 180)  # Default steel blue
            for keyword, color in colors.items():
                if keyword in prompt.lower():
                    bg_color = color
                    break
            
            # Create image with gradient effect
            img = Image.new('RGB', (width, height), bg_color)
            draw = ImageDraw.Draw(img)
            
            # Add gradient overlay
            for y in range(height):
                alpha = int(50 * (y / height))
                overlay_color = tuple(max(0, c - alpha) for c in bg_color)
                draw.line([(0, y), (width, y)], fill=overlay_color)
            
            # Add text
            text = prompt[:80] + "..." if len(prompt) > 80 else prompt
            
            # Try to use a font, fallback to default
            try:
                font = ImageFont.truetype("arial.ttf", 48)
            except:
                try:
                    font = ImageFont.truetype("Arial.ttf", 48)
                except:
                    font = ImageFont.load_default()
            
            # Word wrap text
            words = text.split()
            lines = []
            current_line = []
            
            for word in words:
                test_line = ' '.join(current_line + [word])
                try:
                    bbox = draw.textbbox((0, 0), test_line, font=font)
                    if bbox[2] - bbox[0] < width - 200:
                        current_line.append(word)
                    else:
                        if current_line:
                            lines.append(' '.join(current_line))
                        current_line = [word]
                except:
                    current_line.append(word)
            
            if current_line:
                lines.append(' '.join(current_line))
            
            # Draw text lines
            y_offset = (height - len(lines) * 60) // 2
            for line in lines[:3]:  # Max 3 lines
                try:
                    bbox = draw.textbbox((0, 0), line, font=font)
                    text_width = bbox[2] - bbox[0]
                    x = (width - text_width) // 2
                    
                    # Draw shadow
                    draw.text((x + 3, y_offset + 3), line, fill=(0, 0, 0), font=font)
                    # Draw text
                    draw.text((x, y_offset), line, fill=(255, 255, 255), font=font)
                    y_offset += 60
                except:
                    pass
            
            # Save
            filename = f"scene_{scene_id}_{int(time.time())}.png"
            filepath = self.images_dir / filename
            img.save(filepath, 'PNG')
            
            print(f"[OK] Created placeholder: {filename}")
            return f"images/{filename}"
            
        except Exception as e:
            print(f"[ERROR] Creating placeholder failed: {str(e)}")
            # Last resort - create minimal image
            try:
                from PIL import Image
                img = Image.new('RGB', (1792, 1024), (70, 130, 180))
                filename = f"scene_{scene_id}_simple.png"
                filepath = self.images_dir / filename
                img.save(filepath, 'PNG')
                print(f"[OK] Created simple placeholder: {filename}")
                return f"images/{filename}"
            except:
                return None
