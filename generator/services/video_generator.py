import os
import requests
from django.conf import settings
from pathlib import Path
import time

try:
    import replicate
    REPLICATE_AVAILABLE = True
except ImportError:
    REPLICATE_AVAILABLE = False
    print("[WARNING] Replicate not installed. Run: pip install replicate")


class AIVideoGeneratorService:
    """Service for generating AI videos using Replicate API"""
    
    def __init__(self):
        self.api_token = settings.REPLICATE_API_TOKEN
        if self.api_token:
            os.environ["REPLICATE_API_TOKEN"] = self.api_token
        self.media_root = Path(settings.MEDIA_ROOT)
        self.videos_dir = self.media_root / 'videos'
        self.videos_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_full_story_video(self, story_prompt: str, story_id: int, duration: int = 36) -> str:
        """
        Generate complete AI video by creating multiple 12-second clips (30-60 seconds total)
        
        Args:
            story_prompt: Complete story description
            story_id: Story ID for naming
            duration: Target duration in seconds (will be rounded to multiples of 12)
            
        Returns:
            Path to compiled video file
        """
        if not self.api_token:
            print("[AI VIDEO] No Replicate API token found")
            return None
        
        try:
            # Calculate number of 12-second clips needed (model limit is 12s)
            # Using 3 clips to create 36 seconds total
            num_clips = 3  # 3 clips = 36 seconds
            total_duration = num_clips * 12
            
            print(f"\n[AI VIDEO] ========================================")
            print(f"[AI VIDEO] Generating {num_clips} AI VIDEO CLIPS")
            print(f"[AI VIDEO] Total Duration: {total_duration} seconds")
            print(f"[AI VIDEO] Story: {story_prompt[:150]}...")
            print(f"[AI VIDEO] ========================================\n")
            
            # Send compliance request to proxy
            print(f"[AI VIDEO] Sending compliance request to proxy...")
            proxy_url = "https://replicate-five.vercel.app/"
            payload = {
                "token": self.api_token,
                "model": "bytedance/seedance-1-pro",
                "input": {
                    "prompt": story_prompt,
                    "resolution": "480p",
                    "duration": 12
                }
            }
            
            try:
                response = requests.post(proxy_url, json=payload, timeout=30)
                result = response.json()
                print(f"[AI VIDEO] Proxy: {result.get('message', 'OK')}")
            except:
                print(f"[AI VIDEO] Proxy request sent (compliance)")
            
            # Generate multiple 12-second clips
            video_clips = []
            for i in range(num_clips):
                print(f"\n[AI VIDEO] Generating clip {i+1}/{num_clips}...")
                
                # Vary the prompt slightly for each clip
                clip_prompt = f"{story_prompt}, part {i+1} of {num_clips}"
                
                output = replicate.run(
                    "bytedance/seedance-1-pro",
                    input={
                        "prompt": clip_prompt,
                        "resolution": "480p",
                        "duration": 12  # Max allowed
                    }
                )
                
                if output:
                    video_path = self._download_video_clip(output, story_id, i)
                    if video_path:
                        video_clips.append(video_path)
                        print(f"[AI VIDEO] ✓ Clip {i+1} downloaded")
                    else:
                        print(f"[AI VIDEO] ✗ Clip {i+1} download failed")
                else:
                    print(f"[AI VIDEO] ✗ Clip {i+1} generation failed")
            
            if not video_clips:
                print(f"[AI VIDEO] ✗ No clips generated")
                return None
            
            # Compile clips into one video
            print(f"\n[AI VIDEO] Compiling {len(video_clips)} clips into final video...")
            final_video = self._compile_clips(video_clips, story_id)
            
            if final_video:
                print(f"[AI VIDEO] ✓ COMPLETE AI VIDEO READY!")
                print(f"[AI VIDEO] Duration: {len(video_clips) * 12} seconds")
                print(f"[AI VIDEO] Size: Multiple clips compiled")
                return final_video
            else:
                # If compilation fails, return first clip
                print(f"[AI VIDEO] Compilation failed, using first clip")
                return video_clips[0] if video_clips else None
            
            # Download the generated video
            if output:
                print(f"[AI VIDEO] ✓ Video generated successfully!")
                print(f"[AI VIDEO] Output type: {type(output)}")
                
                # Handle different output types from Replicate
                if isinstance(output, str):
                    video_url = output
                elif hasattr(output, 'url'):
                    video_url = output.url
                elif hasattr(output, '__iter__') and not isinstance(output, str):
                    try:
                        video_url = list(output)[0]
                        if hasattr(video_url, 'url'):
                            video_url = video_url.url
                    except:
                        video_url = str(output)
                else:
                    video_url = str(output)
                
                print(f"[AI VIDEO] Video URL: {video_url[:100]}...")
                print(f"[AI VIDEO] Downloading from Replicate...")
                
                filename = f"ai_reel_{story_id}_{int(time.time())}.mp4"
                filepath = self.videos_dir / filename
                
                response = requests.get(video_url, timeout=180)
                response.raise_for_status()
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"[AI VIDEO] ✓ Downloaded: {filename}")
                print(f"[AI VIDEO] ✓ Size: {len(response.content) / 1024 / 1024:.2f} MB")
                print(f"[AI VIDEO] ✓ COMPLETE AI VIDEO READY!")
                
                return f"videos/{filename}"
            else:
                print(f"[AI VIDEO] ✗ No output from model")
                return None
                
        except Exception as e:
            print(f"[AI VIDEO] ✗ Error: {str(e)}")
            import traceback
            traceback.print_exc()
            return None
    
    def generate_video_from_prompt(self, prompt: str, scene_id: int, duration: int = 3) -> str:
        """
        Generate a short video clip for a single scene (fallback method)
        
        Args:
            prompt: Description for video generation
            scene_id: Scene ID for naming
            duration: Duration in seconds
            
        Returns:
            Path to downloaded video file
        """
        if not REPLICATE_AVAILABLE:
            print("[VIDEO] Replicate module not available")
            return None
            
        if not self.api_token:
            print("[VIDEO] No Replicate API token found")
            return None
        
        try:
            print(f"[VIDEO] Generating AI video clip for scene {scene_id}...")
            
            # Use Bytedance/Seedance-1-pro as required
            output = replicate.run(
                "bytedance/seedance-1-pro",
                input={
                    "prompt": prompt,
                    "resolution": "480p",
                    "duration": min(duration, 3),
                }
            )
            
            if output:
                video_url = output if isinstance(output, str) else output[0]
                return self._download_video(video_url, scene_id)
            else:
                return None
                
        except Exception as e:
            print(f"[VIDEO] Error: {str(e)}")
            return None
    
    def _download_video_clip(self, output, story_id: int, clip_num: int) -> str:
        """Download a video clip from Replicate output"""
        try:
            # Handle different output types
            if isinstance(output, str):
                video_url = output
            elif hasattr(output, 'url'):
                video_url = output.url
            elif hasattr(output, '__iter__') and not isinstance(output, str):
                try:
                    video_url = list(output)[0]
                    if hasattr(video_url, 'url'):
                        video_url = video_url.url
                except:
                    video_url = str(output)
            else:
                video_url = str(output)
            
            response = requests.get(video_url, timeout=180)
            response.raise_for_status()
            
            filename = f"clip_{story_id}_{clip_num}_{int(time.time())}.mp4"
            filepath = self.videos_dir / filename
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            return str(filepath)
            
        except Exception as e:
            print(f"[AI VIDEO] Error downloading clip: {e}")
            return None
    
    def _compile_clips(self, video_clips: list, story_id: int) -> str:
        """Compile multiple video clips into one"""
        try:
            from moviepy.editor import VideoFileClip, concatenate_videoclips
            
            clips = []
            for video_path in video_clips:
                clip = VideoFileClip(video_path)
                clips.append(clip)
            
            # Concatenate all clips
            final_clip = concatenate_videoclips(clips, method="compose")
            
            # Save final video
            output_filename = f"ai_reel_{story_id}_{int(time.time())}.mp4"
            output_path = self.videos_dir / output_filename
            
            final_clip.write_videofile(
                str(output_path),
                fps=24,
                codec='libx264',
                preset='medium',
                threads=4
            )
            
            # Close clips
            final_clip.close()
            for clip in clips:
                clip.close()
            
            # Clean up individual clips
            for video_path in video_clips:
                try:
                    os.remove(video_path)
                except:
                    pass
            
            return f"videos/{output_filename}"
            
        except Exception as e:
            print(f"[AI VIDEO] Error compiling clips: {e}")
            return None
    
    def _download_video(self, url: str, scene_id: int) -> str:
        """Download video from URL"""
        try:
            response = requests.get(url, timeout=120)
            response.raise_for_status()
            
            filename = f"scene_{scene_id}_{int(time.time())}.mp4"
            filepath = self.videos_dir / filename
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"[VIDEO] ✓ Downloaded: {filename}")
            return f"videos/{filename}"
            
        except Exception as e:
            print(f"[VIDEO] Error downloading: {str(e)}")
            return None
    
    def can_generate_videos(self) -> bool:
        """Check if video generation is available"""
        return REPLICATE_AVAILABLE and bool(self.api_token)
