import os
import requests
from django.conf import settings
from pathlib import Path
import time
from gtts import gTTS
import random


class AudioGeneratorService:
    """Service for generating audio: narration, music, and sound effects"""
    
    def __init__(self):
        self.media_root = Path(settings.MEDIA_ROOT)
        self.audio_dir = self.media_root / 'audio'
        self.audio_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_narration(self, text: str, story_id: int) -> str:
        """
        Generate text-to-speech narration for the story
        
        Args:
            text: Story text to narrate
            story_id: Story ID for naming
            
        Returns:
            Path to audio file
        """
        try:
            print(f"[AUDIO] Generating narration...")
            
            # Limit text length for narration
            narration_text = text[:500] if len(text) > 500 else text
            
            # Generate speech using gTTS (free)
            tts = gTTS(text=narration_text, lang='en', slow=False)
            
            filename = f"narration_{story_id}_{int(time.time())}.mp3"
            filepath = self.audio_dir / filename
            
            tts.save(str(filepath))
            
            print(f"[AUDIO] ✓ Narration generated: {filename}")
            return f"audio/{filename}"
            
        except Exception as e:
            print(f"[AUDIO] Error generating narration: {e}")
            return None
    
    def get_background_music(self, theme: str, duration: int) -> str:
        """
        Get background music based on theme
        
        Args:
            theme: Story theme to match music mood
            duration: Duration in seconds
            
        Returns:
            Path to audio file
        """
        try:
            print(f"[AUDIO] Getting background music for theme: {theme[:50]}...")
            
            # Map themes to music moods
            mood = self._get_mood_from_theme(theme)
            
            # Try to download royalty-free music from Pixabay or similar
            music_path = self._download_free_music(mood, duration)
            
            if music_path:
                print(f"[AUDIO] ✓ Background music added")
                return music_path
            else:
                # Create simple ambient sound as fallback
                print(f"[AUDIO] Creating ambient sound...")
                return self._create_ambient_sound(duration)
                
        except Exception as e:
            print(f"[AUDIO] Error getting background music: {e}")
            return None
    
    def _get_mood_from_theme(self, theme: str) -> str:
        """Determine music mood from theme"""
        theme_lower = theme.lower()
        
        if any(word in theme_lower for word in ['space', 'sci-fi', 'future', 'robot', 'alien']):
            return 'electronic'
        elif any(word in theme_lower for word in ['adventure', 'action', 'hero', 'battle']):
            return 'epic'
        elif any(word in theme_lower for word in ['magic', 'fantasy', 'fairy', 'mystical']):
            return 'fantasy'
        elif any(word in theme_lower for word in ['calm', 'peaceful', 'nature', 'meditation']):
            return 'ambient'
        elif any(word in theme_lower for word in ['horror', 'scary', 'dark', 'mystery']):
            return 'dark'
        else:
            return 'cinematic'
    
    def _download_free_music(self, mood: str, duration: int) -> str:
        """Download free royalty-free music"""
        try:
            # Free music URLs (royalty-free, no attribution required)
            # These are example URLs - you can add more sources
            music_sources = {
                'cinematic': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3',
                'electronic': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3',
                'epic': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3',
                'fantasy': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-4.mp3',
                'ambient': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-5.mp3',
                'dark': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-6.mp3',
            }
            
            url = music_sources.get(mood, music_sources['cinematic'])
            
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                filename = f"music_{mood}_{int(time.time())}.mp3"
                filepath = self.audio_dir / filename
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                return f"audio/{filename}"
            
            return None
            
        except Exception as e:
            print(f"[AUDIO] Music download failed: {e}")
            return None
    
    def _create_ambient_sound(self, duration: int) -> str:
        """Create simple ambient sound as fallback"""
        try:
            from pydub import AudioSegment
            from pydub.generators import Sine, WhiteNoise
            
            # Create a simple ambient sound
            duration_ms = duration * 1000
            
            # Low frequency hum
            sine1 = Sine(220).to_audio_segment(duration=duration_ms)
            sine2 = Sine(330).to_audio_segment(duration=duration_ms)
            
            # Mix and reduce volume
            ambient = sine1.overlay(sine2)
            ambient = ambient - 20  # Reduce volume by 20dB
            
            filename = f"ambient_{int(time.time())}.mp3"
            filepath = self.audio_dir / filename
            
            ambient.export(str(filepath), format="mp3")
            
            return f"audio/{filename}"
            
        except Exception as e:
            print(f"[AUDIO] Ambient sound creation failed: {e}")
            return None
    
    def add_audio_to_video(self, video_path: str, narration_path: str = None, 
                          music_path: str = None, story_id: int = None) -> str:
        """
        Add audio (narration and/or music) to video
        
        Args:
            video_path: Path to video file
            narration_path: Path to narration audio (optional)
            music_path: Path to background music (optional)
            story_id: Story ID for naming
            
        Returns:
            Path to video with audio
        """
        try:
            from moviepy.editor import VideoFileClip, AudioFileClip, CompositeAudioClip
            
            print(f"[AUDIO] Adding audio to video...")
            
            # Load video
            full_video_path = self.media_root / video_path
            video = VideoFileClip(str(full_video_path))
            
            audio_clips = []
            
            # Add narration
            if narration_path:
                narration_full_path = self.media_root / narration_path
                if narration_full_path.exists():
                    narration = AudioFileClip(str(narration_full_path))
                    # Loop narration if needed
                    if narration.duration < video.duration:
                        narration = narration.audio_loop(duration=video.duration)
                    else:
                        narration = narration.subclip(0, video.duration)
                    audio_clips.append(narration)
                    print(f"[AUDIO] ✓ Narration added")
            
            # Add background music
            if music_path:
                music_full_path = self.media_root / music_path
                if music_full_path.exists():
                    music = AudioFileClip(str(music_full_path))
                    # Loop music if needed
                    if music.duration < video.duration:
                        music = music.audio_loop(duration=video.duration)
                    else:
                        music = music.subclip(0, video.duration)
                    # Reduce music volume to 30% so narration is clear
                    music = music.volumex(0.3)
                    audio_clips.append(music)
                    print(f"[AUDIO] ✓ Background music added")
            
            if audio_clips:
                # Combine all audio
                if len(audio_clips) > 1:
                    final_audio = CompositeAudioClip(audio_clips)
                else:
                    final_audio = audio_clips[0]
                
                # Set audio to video
                video = video.set_audio(final_audio)
                
                # Save video with audio
                output_filename = f"reel_with_audio_{story_id}_{int(time.time())}.mp4"
                output_path = self.media_root / 'videos' / output_filename
                
                video.write_videofile(
                    str(output_path),
                    codec='libx264',
                    audio_codec='aac',
                    temp_audiofile='temp-audio.m4a',
                    remove_temp=True,
                    preset='medium',
                    threads=4
                )
                
                # Close clips
                video.close()
                for clip in audio_clips:
                    clip.close()
                
                print(f"[AUDIO] ✓ Video with audio ready!")
                return f"videos/{output_filename}"
            else:
                print(f"[AUDIO] No audio to add")
                return video_path
                
        except Exception as e:
            print(f"[AUDIO] Error adding audio to video: {e}")
            import traceback
            traceback.print_exc()
            return video_path  # Return original video if audio fails
