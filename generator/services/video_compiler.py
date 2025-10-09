import os
from pathlib import Path
from typing import List, Dict
from django.conf import settings
from moviepy.editor import (
    ImageClip, 
    concatenate_videoclips, 
    CompositeVideoClip
)
from moviepy.video.fx.all import fadein, fadeout
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from generator.services.audio_manager import AudioManager


class VideoCompilerService:
    """Service for compiling images and text into video reels"""
    
    def __init__(self):
        self.media_root = Path(settings.MEDIA_ROOT)
        self.videos_dir = self.media_root / 'videos'
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.audio_manager = AudioManager()
    
    def compile_reel(self, scenes: List[Dict], story_id: int) -> tuple[str, float]:
        """
        Compile scenes into a video reel.
        
        Args:
            scenes: List of scene dicts with 'image_path', 'description', 'duration'
            story_id: The story ID for naming the file
            
        Returns:
            Tuple of (video_path, total_duration)
        """
        try:
            clips = []
            total_duration = 0
            
            for scene in scenes:
                # Create clip for this scene
                clip = self._create_scene_clip(scene)
                if clip:
                    clips.append(clip)
                    total_duration += scene.get('duration', 3.0)
            
            if not clips:
                raise Exception("No valid clips to compile")
            
            # Concatenate all clips
            final_clip = concatenate_videoclips(clips, method="compose")
            
            # Add fade in/out effects
            final_clip = fadein(final_clip, duration=0.5)
            final_clip = fadeout(final_clip, duration=0.5)
            
            # Generate output filename
            output_filename = f"reel_{story_id}.mp4"
            output_path = self.videos_dir / output_filename
            
            # Write the video file
            final_clip.write_videofile(
                str(output_path),
                fps=24,
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                preset='medium',
                threads=4
            )
            
            # Close clips to free memory
            final_clip.close()
            for clip in clips:
                clip.close()
            
            # Add background audio if available
            theme = scenes[0].get('theme', '') if scenes else ''
            video_with_audio = self.audio_manager.add_audio_to_video(
                str(output_path),
                theme=theme,
                music_volume=0.3
            )
            
            # If audio was added, update the path
            if video_with_audio != str(output_path):
                output_filename = Path(video_with_audio).name
            
            return f"videos/{output_filename}", total_duration
            
        except Exception as e:
            raise Exception(f"Error compiling video: {str(e)}")
    
    def _create_scene_clip(self, scene: Dict) -> ImageClip:
        """Create a video clip for a single scene"""
        try:
            # Get image path
            image_path = scene.get('image_path', '')
            if not image_path:
                print("No image path provided")
                return None
            
            full_image_path = self.media_root / image_path
            
            if not full_image_path.exists():
                print(f"Image not found: {full_image_path}")
                return None
            
            # Check if file is valid
            try:
                test_img = Image.open(full_image_path)
                test_img.verify()
                test_img.close()
            except Exception as e:
                print(f"Invalid image file {full_image_path}: {e}")
                return None
            
            # Add text overlay to image using PIL (no ImageMagick needed)
            description = scene.get('description', '')
            if description:
                full_image_path = self._add_text_to_image(full_image_path, description)
            
            # Create image clip
            duration = scene.get('duration', 3.0)
            clip = ImageClip(str(full_image_path), duration=duration)
            
            # Resize to standard reel size
            clip = clip.resize(height=1080)
            
            # Add smooth transitions
            clip = fadein(clip, duration=0.3)
            clip = fadeout(clip, duration=0.3)
            
            return clip
            
        except Exception as e:
            print(f"Error creating scene clip: {str(e)}")
            return None
    
    def _add_text_to_image(self, image_path: Path, text: str) -> Path:
        """Add text overlay to image using PIL (no ImageMagick needed)"""
        try:
            # Open the image
            img = Image.open(image_path)
            draw = ImageDraw.Draw(img, 'RGBA')
            
            # Truncate text if too long
            max_length = 120
            if len(text) > max_length:
                text = text[:max_length] + "..."
            
            # Try to use a nice font, fallback to default
            try:
                font = ImageFont.truetype("arial.ttf", 36)
            except:
                try:
                    font = ImageFont.truetype("Arial.ttf", 36)
                except:
                    font = ImageFont.load_default()
            
            # Wrap text to fit image width
            words = text.split()
            lines = []
            current_line = []
            
            for word in words:
                test_line = ' '.join(current_line + [word])
                bbox = draw.textbbox((0, 0), test_line, font=font)
                if bbox[2] - bbox[0] < img.width - 100:
                    current_line.append(word)
                else:
                    if current_line:
                        lines.append(' '.join(current_line))
                    current_line = [word]
            
            if current_line:
                lines.append(' '.join(current_line))
            
            # Limit to 3 lines
            lines = lines[:3]
            
            # Calculate text position
            line_height = 45
            total_height = len(lines) * line_height
            y_start = img.height - total_height - 60
            
            # Draw semi-transparent background
            bg_padding = 20
            bg_y = y_start - bg_padding
            bg_height = total_height + (bg_padding * 2)
            draw.rectangle(
                [(0, bg_y), (img.width, bg_y + bg_height)],
                fill=(0, 0, 0, 180)
            )
            
            # Draw text
            for i, line in enumerate(lines):
                bbox = draw.textbbox((0, 0), line, font=font)
                text_width = bbox[2] - bbox[0]
                x = (img.width - text_width) // 2
                y = y_start + (i * line_height)
                
                # Draw shadow
                draw.text((x + 2, y + 2), line, font=font, fill=(0, 0, 0, 255))
                # Draw text
                draw.text((x, y), line, font=font, fill=(255, 255, 255, 255))
            
            # Save with text overlay
            output_path = image_path.parent / f"text_{image_path.name}"
            img.save(output_path)
            
            return output_path
            
        except Exception as e:
            print(f"Error adding text to image: {str(e)}")
            return image_path  # Return original if text overlay fails
    
    def create_thumbnail(self, video_path: str, story_id: int) -> str:
        """Create a thumbnail from the video"""
        try:
            from moviepy.editor import VideoFileClip
            
            full_video_path = self.media_root / video_path
            
            # Load video
            video = VideoFileClip(str(full_video_path))
            
            # Get frame at 1 second (or middle if video is shorter)
            time = min(1.0, video.duration / 2)
            frame = video.get_frame(time)
            
            # Save as image
            from PIL import Image
            thumbnail_filename = f"thumbnail_{story_id}.jpg"
            thumbnail_path = self.videos_dir / thumbnail_filename
            
            img = Image.fromarray(frame)
            img.thumbnail((640, 360))
            img.save(thumbnail_path, 'JPEG', quality=85)
            
            video.close()
            
            return f"videos/{thumbnail_filename}"
            
        except Exception as e:
            print(f"Error creating thumbnail: {str(e)}")
            return ""
