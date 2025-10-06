import json
import requests
from django.conf import settings
from typing import Dict, List, Tuple


class StoryGeneratorService:
    """Service for generating AI-powered stories based on themes using FREE APIs"""
    
    def __init__(self):
        # Using Hugging Face's free API (no payment required)
        self.hf_api_key = settings.HUGGINGFACE_API_KEY if hasattr(settings, 'HUGGINGFACE_API_KEY') else None
        self.use_free_api = True
    
    def generate_story(self, theme: str) -> Tuple[str, str, List[Dict]]:
        """
        Generate a complete story with scenes based on the given theme.
        
        Args:
            theme: The theme/topic for the story
            
        Returns:
            Tuple of (title, full_story, scenes_list)
            scenes_list is a list of dicts with 'scene_number', 'description', 'visual_prompt'
        """
        try:
            if self.hf_api_key:
                # Use Hugging Face API (Free tier available)
                content = self._generate_with_huggingface(theme)
            else:
                # Use template-based generation (completely free, no API needed)
                content = self._generate_with_template(theme)
            
            return self._parse_story_response(content, theme)
            
        except Exception as e:
            # Fallback to template if API fails
            print(f"API error, using template: {str(e)}")
            content = self._generate_with_template(theme)
            return self._parse_story_response(content, theme)
    
    def _generate_with_huggingface(self, theme: str) -> str:
        """Generate story using Hugging Face's free API"""
        # Try multiple free models for better availability
        models = [
            "mistralai/Mistral-7B-Instruct-v0.2",
            "meta-llama/Llama-2-7b-chat-hf",
            "google/flan-t5-xxl"
        ]
        
        prompt = self._create_story_prompt(theme)
        
        for model in models:
            try:
                API_URL = f"https://api-inference.huggingface.co/models/{model}"
                headers = {"Authorization": f"Bearer {self.hf_api_key}"}
                
                payload = {
                    "inputs": prompt,
                    "parameters": {
                        "max_new_tokens": 1000,
                        "temperature": 0.8,
                        "return_full_text": False
                    }
                }
                
                response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
                
                if response.status_code == 200:
                    result = response.json()
                    if isinstance(result, list) and len(result) > 0:
                        generated = result[0].get('generated_text', '')
                        if generated:
                            return generated
                    elif isinstance(result, dict) and 'generated_text' in result:
                        return result['generated_text']
            except Exception as e:
                print(f"Model {model} failed: {e}")
                continue
        
        # If all models fail, use template
        return ''
    
    def _generate_with_template(self, theme: str) -> str:
        """Generate story using templates (completely free, no API needed)"""
        # Create a structured story based on the theme
        title = f"The Tale of {theme}"
        
        # Generate story content
        story = f"""In a world where {theme.lower()} was more than just a concept, an extraordinary journey began.

The story unfolds across breathtaking landscapes and moments of wonder. Each scene reveals a new chapter in this captivating tale, where imagination meets reality.

Through challenges and triumphs, the narrative weaves together elements of adventure, emotion, and discovery. The journey transforms not just the characters, but everyone who witnesses it.

As the tale reaches its conclusion, we're reminded that every great story about {theme.lower()} leaves a lasting impact on those who experience it."""
        
        # Generate scenes - FIXED FORMAT
        scenes_text = f"""SCENES:
1. Opening scene introducing {theme} | VISUAL: A wide cinematic shot of {theme}, dramatic lighting, high quality, detailed, 480p resolution
2. The journey begins with anticipation | VISUAL: Character exploring {theme}, cinematic composition, vibrant colors, professional quality
3. Challenges and obstacles emerge | VISUAL: Dynamic action scene with {theme}, dramatic tension, moody atmosphere, cinematic lighting
4. A moment of discovery and wonder | VISUAL: Magical moment in {theme}, glowing light, ethereal atmosphere, artistic composition
5. Overcoming the main challenge | VISUAL: Triumphant scene in {theme}, bright hopeful lighting, inspiring composition
6. The climax of the adventure | VISUAL: Epic culmination scene with {theme}, dramatic sky, powerful composition, cinematic masterpiece
7. Resolution and peaceful ending | VISUAL: Peaceful closing scene of {theme}, warm colors, serene atmosphere, beautiful landscape"""
        
        return f"TITLE: {title}\n\nSTORY:\n{story}\n\n{scenes_text}"
    
    def _create_story_prompt(self, theme: str) -> str:
        """Create the prompt for story generation"""
        return f"""Create a short, engaging story based on the theme: "{theme}"

The story should be perfect for a 30-60 second video reel. Break it down into 5-7 distinct visual scenes.

Please format your response EXACTLY as follows:

TITLE: [Story Title]

STORY:
[Write the complete story in 3-4 paragraphs]

SCENES:
1. [Scene description for narration] | VISUAL: [Detailed visual prompt for image generation]
2. [Scene description for narration] | VISUAL: [Detailed visual prompt for image generation]
3. [Scene description for narration] | VISUAL: [Detailed visual prompt for image generation]
[Continue for 5-7 scenes]

Make each visual prompt detailed and specific, describing the setting, characters, mood, and visual style (e.g., "cinematic", "artistic", "realistic").
"""
    
    def _parse_story_response(self, content: str, theme: str) -> Tuple[str, str, List[Dict]]:
        """Parse the AI response into structured data"""
        lines = content.strip().split('\n')
        
        title = theme  # Default title
        story = ""
        scenes = []
        
        current_section = None
        story_lines = []
        scene_lines = []
        
        for line in lines:
            line = line.strip()
            
            if line.startswith('TITLE:'):
                title = line.replace('TITLE:', '').strip()
            elif line.startswith('STORY:'):
                current_section = 'story'
            elif line.startswith('SCENES:'):
                current_section = 'scenes'
                if story_lines:
                    story = '\n'.join(story_lines).strip()
            elif current_section == 'story' and line:
                story_lines.append(line)
            elif current_section == 'scenes' and line:
                scene_lines.append(line)
        
        # If story wasn't captured yet
        if not story and story_lines:
            story = '\n'.join(story_lines).strip()
        
        # Parse scenes - IMPROVED PARSER
        for scene_line in scene_lines:
            # Check if line has scene format
            if '|' in scene_line and 'VISUAL:' in scene_line:
                try:
                    # Extract scene number
                    parts = scene_line.split('.', 1)
                    if len(parts) >= 2:
                        scene_number = int(parts[0].strip())
                        rest = parts[1]
                        
                        # Split by | VISUAL:
                        if '| VISUAL:' in rest:
                            desc_visual = rest.split('| VISUAL:', 1)
                            description = desc_visual[0].strip()
                            visual_prompt = desc_visual[1].strip()
                            
                            scenes.append({
                                'scene_number': scene_number,
                                'description': description,
                                'visual_prompt': visual_prompt
                            })
                            print(f"[PARSER] OK Parsed scene {scene_number}")
                except Exception as e:
                    print(f"[PARSER] Failed to parse line: {scene_line[:50]}... Error: {e}")
                    continue
        
        # If no scenes were parsed, create default scenes
        if not scenes:
            print(f"[PARSER] No scenes parsed, creating defaults...")
            scenes = self._create_default_scenes(story if story else theme, theme)
        
        print(f"[PARSER] Final scene count: {len(scenes)}")
        return title, story, scenes
    
    def _create_default_scenes(self, story: str, theme: str) -> List[Dict]:
        """Create default scenes if parsing fails"""
        # Split story into sentences
        sentences = [s.strip() for s in story.split('.') if s.strip()]
        
        scenes = []
        num_scenes = min(6, max(3, len(sentences) // 2))
        
        for i in range(num_scenes):
            idx = i * len(sentences) // num_scenes
            if idx < len(sentences):
                description = sentences[idx]
                scenes.append({
                    'scene_number': i + 1,
                    'description': description,
                    'visual_prompt': f"{theme}, {description}, cinematic, high quality"
                })
        
        return scenes
