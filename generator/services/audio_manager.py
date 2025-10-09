"""
Audio Manager for AI Reels
Adds background music and environment sounds to videos
"""

import os
import random
from pathlib import Path
from moviepy.editor import VideoFileClip, AudioFileClip, CompositeAudioClip
from moviepy.audio.fx.all import volumex
import requests


class AudioManager:
    """
    Manages background music and sound effects for videos
    """
    
    # Theme-based music mapping
    THEME_MUSIC = {
        'space': ['ambient', 'electronic', 'cinematic'],
        'underwater': ['ambient', 'calm', 'nature'],
        'forest': ['nature', 'calm', 'acoustic'],
        'cyberpunk': ['electronic', 'synthwave', 'upbeat'],
        'adventure': ['cinematic', 'epic', 'upbeat'],
        'fantasy': ['orchestral', 'magical', 'cinematic'],
        'desert': ['ethnic', 'ambient', 'mysterious'],
        'arctic': ['ambient', 'calm', 'atmospheric'],
        'medieval': ['orchestral', 'folk', 'epic'],
        'tropical': ['upbeat', 'tropical', 'happy'],
    }
    
    # Free music sources (royalty-free)
    FREE_MUSIC_APIS = {
        'pixabay': 'https://pixabay.com/api/videos/',  # Has audio API too
        'freesound': 'https://freesound.org/apiv2/',
    }
    
    def __init__(self):
        self.audio_dir = Path('media/audio')
        self.audio_dir.mkdir(parents=True, exist_ok=True)
        
        # Create subdirectories
        (self.audio_dir / 'music').mkdir(exist_ok=True)
        (self.audio_dir / 'effects').mkdir(exist_ok=True)
    
    def add_audio_to_video(self, video_path, theme='', output_path=None, 
                          music_volume=0.3, effects_volume=0.5):
        """
        Add background music and sound effects to video
        
        Args:
            video_path: Path to input video
            theme: Theme of the video (for music selection)
            output_path: Path for output video (default: adds _audio suffix)
            music_volume: Background music volume (0.0 to 1.0)
            effects_volume: Sound effects volume (0.0 to 1.0)
            
        Returns:
            Path to video with audio
        """
        try:
            print(f"\n[AUDIO] Adding audio to video...")
            print(f"[AUDIO] Theme: {theme}")
            
            # Load video
            video = VideoFileClip(str(video_path))
            duration = video.duration
            
            print(f"[AUDIO] Video duration: {duration}s")
            
            # Get or generate background music
            music_path = self._get_background_music(theme, duration)
            
            if not music_path:
                print("[AUDIO] ⚠ No music found, using video without audio")
                return video_path
            
            # Load and adjust music
            music = AudioFileClip(str(music_path))
            
            # Loop music if needed
            if music.duration < duration:
                loops_needed = int(duration / music.duration) + 1
                print(f"[AUDIO] Looping music {loops_needed} times")
                music = music.loop(n=loops_needed)
            
            # Trim to video length
            music = music.subclip(0, duration)
            
            # Adjust volume
            music = music.volumex(music_volume)
            
            # Add fade in/out
            music = music.audio_fadein(2).audio_fadeout(2)
            
            # Combine audio tracks
            if video.audio:
                # Mix with existing audio
                final_audio = CompositeAudioClip([video.audio, music])
            else:
                final_audio = music
            
            # Set audio to video
            final_video = video.set_audio(final_audio)
            
            # Determine output path
            if not output_path:
                video_path_obj = Path(video_path)
                output_path = video_path_obj.parent / f"{video_path_obj.stem}_with_audio{video_path_obj.suffix}"
            
            # Write video with audio
            print(f"[AUDIO] Writing video with audio...")
            final_video.write_videofile(
                str(output_path),
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                fps=24,
                preset='medium'
            )
            
            # Clean up
            video.close()
            music.close()
            final_video.close()
            
            print(f"[AUDIO] ✓ Audio added successfully!")
            print(f"[AUDIO] Output: {output_path}")
            
            return str(output_path)
            
        except Exception as e:
            print(f"[AUDIO] ✗ Error adding audio: {str(e)}")
            return video_path
    
    def _get_background_music(self, theme, duration):
        """Get appropriate background music for theme"""
        
        # First, check for local music files
        local_music = self._get_local_music(theme)
        if local_music:
            return local_music
        
        # If no local music, generate or download
        return self._generate_background_music(theme, duration)
    
    def _get_local_music(self, theme):
        """Check for existing local music files"""
        music_dir = self.audio_dir / 'music'
        
        # Look for theme-specific music
        theme_lower = theme.lower()
        for keyword in ['space', 'underwater', 'forest', 'cyber', 'adventure', 
                       'fantasy', 'desert', 'arctic', 'medieval', 'tropical']:
            if keyword in theme_lower:
                pattern = f"*{keyword}*.mp3"
                matches = list(music_dir.glob(pattern))
                if matches:
                    return random.choice(matches)
        
        # Return any available music
        all_music = list(music_dir.glob("*.mp3")) + list(music_dir.glob("*.wav"))
        if all_music:
            return random.choice(all_music)
        
        return None
    
    def _generate_background_music(self, theme, duration):
        """
        Generate or download background music
        For now, creates a simple tone. You can integrate with:
        - Suno API (AI music generation)
        - Pixabay API (free music)
        - Freesound API (sound effects)
        """
        
        print("[AUDIO] No local music found")
        print("[AUDIO] Tip: Add MP3 files to media/audio/music/ folder")
        print("[AUDIO] Or integrate with Suno/Pixabay API for AI-generated music")
        
        # For now, return None (video will have no music)
        # You can add API integration here
        return None
    
    def create_simple_background_tone(self, duration, output_path=None):
        """
        Create a simple ambient tone (placeholder)
        Better to use real music files or AI-generated music
        """
        try:
            from pydub import AudioSegment
            from pydub.generators import Sine
            
            # Create ambient tone
            tone = Sine(220).to_audio_segment(duration=int(duration * 1000))
            tone = tone - 20  # Reduce volume
            
            if not output_path:
                output_path = self.audio_dir / 'music' / 'ambient_tone.mp3'
            
            tone.export(str(output_path), format='mp3')
            return output_path
            
        except Exception as e:
            print(f"[AUDIO] Could not create tone: {e}")
            return None
    
    def download_free_music(self, theme, duration, api_key=None):
        """
        Download free music from Pixabay or similar services
        
        Args:
            theme: Theme for music search
            duration: Required duration
            api_key: API key for the service
            
        Returns:
            Path to downloaded music file
        """
        # This is a placeholder - you can implement actual API calls
        # Example: Pixabay Music API, Freesound API, etc.
        
        print("[AUDIO] Free music download not implemented yet")
        print("[AUDIO] You can:")
        print("  1. Add MP3 files to media/audio/music/")
        print("  2. Use YouTube Audio Library (download manually)")
        print("  3. Use Pixabay Music (free, no attribution)")
        print("  4. Integrate Suno API for AI music generation")
        
        return None
    
    def add_sound_effects(self, video_path, effects_list):
        """
        Add sound effects at specific timestamps
        
        Args:
            video_path: Path to video
            effects_list: List of (timestamp, effect_name) tuples
            
        Example:
            effects = [
                (0, 'whoosh'),
                (5, 'impact'),
                (10, 'magic')
            ]
        """
        # Placeholder for sound effects
        # You can add implementation for specific sound effects
        pass


# Helper function to add audio to existing videos
def add_audio_to_reel(video_path, theme='', music_volume=0.3):
    """
    Convenience function to add audio to a reel
    
    Usage:
        new_path = add_audio_to_reel('media/videos/reel_123.mp4', 'space adventure')
    """
    manager = AudioManager()
    return manager.add_audio_to_video(video_path, theme, music_volume=music_volume)


# Example usage
if __name__ == "__main__":
    # Test the audio manager
    manager = AudioManager()
    
    print("\n" + "="*60)
    print("AUDIO MANAGER TEST")
    print("="*60)
    
    print("\nTo use audio in your videos:")
    print("1. Add MP3 files to: media/audio/music/")
    print("2. Name them with themes: space_ambient.mp3, forest_calm.mp3, etc.")
    print("3. Audio will be automatically added to videos")
    
    print("\nRecommended free music sources:")
    print("- YouTube Audio Library: https://studio.youtube.com/")
    print("- Pixabay Music: https://pixabay.com/music/")
    print("- Free Music Archive: https://freemusicarchive.org/")
    print("- Incompetech: https://incompetech.com/")
    
    print("\nExample usage:")
    print("  python -c \"from generator.services.audio_manager import add_audio_to_reel; add_audio_to_reel('media/videos/reel.mp4', 'space')\"")
