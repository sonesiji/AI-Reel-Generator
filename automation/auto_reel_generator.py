"""
Automated AI Reel Generator
Generates random themed reels and optionally posts to social media
"""

import os
import sys
import random
import argparse
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Django setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ai_Reel_Project.settings')
import django
django.setup()

from generator.models import Story, Reel
from generator.services.story_generator import StoryGenerator
from generator.services.image_generator import ImageGenerator
from generator.services.video_generator import VideoGenerator
from automation.social_media.instagram_poster import InstagramPoster
from automation.social_media.youtube_poster import YouTubePoster


class AutoReelGenerator:
    """Automated reel generation and posting"""
    
    # Random theme templates
    THEMES = [
        "A magical forest adventure with mystical creatures",
        "Underwater city with bioluminescent sea creatures",
        "Futuristic cyberpunk city at night with neon lights",
        "Space adventure with astronauts exploring alien planets",
        "Ancient Egyptian temple discovery",
        "Steampunk airship journey through clouds",
        "Enchanted castle with dragons and knights",
        "Tropical paradise island with hidden treasures",
        "Arctic expedition with polar bears and aurora",
        "Desert oasis with mysterious ancient ruins",
        "Jungle temple with exotic wildlife",
        "Floating islands in the sky",
        "Deep space nebula exploration",
        "Medieval fantasy tavern scene",
        "Volcanic landscape with lava flows",
        "Crystal cave with glowing minerals",
        "Abandoned space station mystery",
        "Underwater coral reef ecosystem",
        "Mountain peak adventure at sunrise",
        "Mystical portal to another dimension"
    ]
    
    def __init__(self):
        self.story_gen = StoryGenerator()
        self.image_gen = ImageGenerator()
        self.video_gen = VideoGenerator()
        
        # Social media posters (optional)
        self.instagram = None
        self.youtube = None
        
        try:
            self.instagram = InstagramPoster()
            print("[AUTO] ✓ Instagram poster initialized")
        except:
            print("[AUTO] ⚠ Instagram poster not configured")
        
        try:
            self.youtube = YouTubePoster()
            print("[AUTO] ✓ YouTube poster initialized")
        except:
            print("[AUTO] ⚠ YouTube poster not configured")
    
    def generate_random_theme(self):
        """Pick a random theme"""
        return random.choice(self.THEMES)
    
    def generate_reel(self, theme=None, auto_post=False, platforms=None):
        """
        Generate a complete reel
        
        Args:
            theme: Theme for the reel (random if None)
            auto_post: Whether to post to social media
            platforms: List of platforms to post to ['instagram', 'youtube']
            
        Returns:
            dict: Result with reel info and posting status
        """
        try:
            # Step 1: Generate theme
            if not theme:
                theme = self.generate_random_theme()
            
            print(f"\n{'='*60}")
            print(f"[AUTO] GENERATING REEL")
            print(f"[AUTO] Theme: {theme}")
            print(f"{'='*60}\n")
            
            # Step 2: Create story
            print("[AUTO] Step 1/4: Creating story...")
            story = Story.objects.create(
                theme=theme,
                title=f"The Tale of {theme}",
                status='processing'
            )
            
            # Step 3: Generate story content
            print("[AUTO] Step 2/4: Generating story content...")
            story_content = self.story_gen.generate_story(theme)
            story.content = story_content
            story.save()
            
            # Step 4: Generate scenes and images
            print("[AUTO] Step 3/4: Generating scenes and images...")
            scenes = self.story_gen.create_scenes(story)
            
            for scene in scenes:
                image_path = self.image_gen.generate_image(scene.description)
                if image_path:
                    scene.image_path = image_path
                    scene.save()
            
            # Step 5: Generate video
            print("[AUTO] Step 4/4: Generating video...")
            video_path = self.video_gen.generate_ai_video(story.content, story.id)
            
            if not video_path:
                print("[AUTO] ✗ Video generation failed")
                story.status = 'failed'
                story.save()
                return {'success': False, 'error': 'Video generation failed'}
            
            # Create reel record
            reel = Reel.objects.create(
                story=story,
                video_path=video_path,
                status='completed',
                duration=36.0  # 36 seconds
            )
            
            story.status = 'completed'
            story.save()
            
            print(f"\n[AUTO] ✓ Reel generated successfully!")
            print(f"[AUTO] Video: {video_path}")
            print(f"[AUTO] Reel ID: {reel.id}")
            
            result = {
                'success': True,
                'reel_id': reel.id,
                'story_id': story.id,
                'theme': theme,
                'video_path': video_path,
                'url': f"http://localhost:8000/result/{story.id}/"
            }
            
            # Step 6: Auto-post to social media
            if auto_post and platforms:
                result['social_media'] = self._post_to_social_media(
                    reel, story, platforms
                )
            
            return result
            
        except Exception as e:
            print(f"[AUTO] ✗ Error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def _post_to_social_media(self, reel, story, platforms):
        """Post reel to social media platforms"""
        results = {}
        
        # Get full video URL
        video_url = f"http://localhost:8000{reel.video_path}"
        video_path = str(Path(project_root) / reel.video_path.lstrip('/'))
        
        caption = f"🎬 {story.title}\n\n{story.theme}\n\n#AI #AIGenerated #Shorts #Reels"
        
        # Instagram
        if 'instagram' in platforms and self.instagram:
            print("\n[AUTO] Posting to Instagram...")
            try:
                ig_result = self.instagram.upload_video(
                    video_url=video_url,
                    caption=caption[:2200]  # Instagram limit
                )
                results['instagram'] = ig_result
                if ig_result.get('success'):
                    print(f"[AUTO] ✓ Posted to Instagram: {ig_result.get('permalink')}")
                else:
                    print(f"[AUTO] ✗ Instagram failed: {ig_result.get('error')}")
            except Exception as e:
                results['instagram'] = {'success': False, 'error': str(e)}
                print(f"[AUTO] ✗ Instagram error: {e}")
        
        # YouTube
        if 'youtube' in platforms and self.youtube:
            print("\n[AUTO] Posting to YouTube...")
            try:
                yt_result = self.youtube.upload_video(
                    video_path=video_path,
                    title=story.title[:100],
                    description=f"{story.theme}\n\n#Shorts #AI #AIGenerated",
                    tags=['AI', 'Shorts', 'AIGenerated', 'Technology'],
                    is_short=True
                )
                results['youtube'] = yt_result
                if yt_result.get('success'):
                    print(f"[AUTO] ✓ Posted to YouTube: {yt_result.get('url')}")
                else:
                    print(f"[AUTO] ✗ YouTube failed: {yt_result.get('error')}")
            except Exception as e:
                results['youtube'] = {'success': False, 'error': str(e)}
                print(f"[AUTO] ✗ YouTube error: {e}")
        
        return results
    
    def batch_generate(self, count=5, auto_post=False, platforms=None):
        """Generate multiple reels in batch"""
        results = []
        
        print(f"\n{'='*60}")
        print(f"[AUTO] BATCH GENERATION: {count} reels")
        print(f"{'='*60}\n")
        
        for i in range(count):
            print(f"\n[AUTO] Generating reel {i+1}/{count}...")
            result = self.generate_reel(auto_post=auto_post, platforms=platforms)
            results.append(result)
            
            if result.get('success'):
                print(f"[AUTO] ✓ Reel {i+1}/{count} completed")
            else:
                print(f"[AUTO] ✗ Reel {i+1}/{count} failed: {result.get('error')}")
        
        # Summary
        successful = sum(1 for r in results if r.get('success'))
        print(f"\n{'='*60}")
        print(f"[AUTO] BATCH COMPLETE: {successful}/{count} successful")
        print(f"{'='*60}\n")
        
        return results


def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description='Automated AI Reel Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate single reel with random theme
  python automation/auto_reel_generator.py
  
  # Generate with specific theme
  python automation/auto_reel_generator.py --theme "Space adventure"
  
  # Generate 5 reels
  python automation/auto_reel_generator.py --count 5
  
  # Generate and post to Instagram
  python automation/auto_reel_generator.py --auto-post --platform instagram
  
  # Generate and post to both platforms
  python automation/auto_reel_generator.py --auto-post --platform instagram youtube
  
  # Batch generate and post
  python automation/auto_reel_generator.py --count 10 --auto-post --platform youtube
        """
    )
    
    parser.add_argument('--theme', type=str, help='Theme for the reel')
    parser.add_argument('--count', type=int, default=1, help='Number of reels to generate')
    parser.add_argument('--auto-post', action='store_true', help='Auto-post to social media')
    parser.add_argument('--platform', nargs='+', choices=['instagram', 'youtube'], 
                       help='Social media platforms to post to')
    
    args = parser.parse_args()
    
    # Create generator
    generator = AutoReelGenerator()
    
    # Generate reels
    if args.count == 1:
        result = generator.generate_reel(
            theme=args.theme,
            auto_post=args.auto_post,
            platforms=args.platform
        )
        
        if result.get('success'):
            print(f"\n✓ Success! View at: {result.get('url')}")
        else:
            print(f"\n✗ Failed: {result.get('error')}")
    else:
        results = generator.batch_generate(
            count=args.count,
            auto_post=args.auto_post,
            platforms=args.platform
        )


if __name__ == "__main__":
    main()
