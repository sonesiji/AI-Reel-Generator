"""
Instagram Reels Auto-Poster
Uses Instagram Graph API to automatically post reels
"""

import os
import requests
import time
from pathlib import Path


class InstagramPoster:
    """
    Post videos to Instagram Reels using Instagram Graph API
    
    Requirements:
    1. Facebook App with Instagram Graph API access
    2. Instagram Business Account
    3. Access Token with instagram_content_publish permission
    
    Setup Guide: https://developers.facebook.com/docs/instagram-api/guides/content-publishing
    """
    
    def __init__(self, access_token=None, instagram_account_id=None):
        """
        Initialize Instagram poster
        
        Args:
            access_token: Instagram Graph API access token
            instagram_account_id: Instagram Business Account ID
        """
        self.access_token = access_token or os.getenv('INSTAGRAM_ACCESS_TOKEN')
        self.account_id = instagram_account_id or os.getenv('INSTAGRAM_ACCOUNT_ID')
        self.api_version = 'v21.0'
        self.base_url = f'https://graph.facebook.com/{self.api_version}'
        
        if not self.access_token or not self.account_id:
            raise ValueError("Instagram access token and account ID are required")
    
    def upload_video(self, video_path, caption, cover_url=None):
        """
        Upload video to Instagram Reels
        
        Args:
            video_path: Path to video file (or public URL)
            caption: Caption text for the reel
            cover_url: Optional cover image URL
            
        Returns:
            dict: Response with media ID and status
        """
        try:
            print(f"\n[INSTAGRAM] Starting upload process...")
            print(f"[INSTAGRAM] Video: {video_path}")
            print(f"[INSTAGRAM] Caption: {caption[:50]}...")
            
            # Step 1: Create media container
            container_id = self._create_media_container(video_path, caption, cover_url)
            
            if not container_id:
                return {"success": False, "error": "Failed to create media container"}
            
            # Step 2: Check upload status
            status = self._check_upload_status(container_id)
            
            if status != "FINISHED":
                return {"success": False, "error": f"Upload status: {status}"}
            
            # Step 3: Publish the reel
            media_id = self._publish_media(container_id)
            
            if media_id:
                print(f"[INSTAGRAM] ✓ Successfully posted! Media ID: {media_id}")
                return {
                    "success": True,
                    "media_id": media_id,
                    "permalink": self._get_permalink(media_id)
                }
            else:
                return {"success": False, "error": "Failed to publish media"}
                
        except Exception as e:
            print(f"[INSTAGRAM] ✗ Error: {str(e)}")
            return {"success": False, "error": str(e)}
    
    def _create_media_container(self, video_url, caption, cover_url=None):
        """Create media container for the reel"""
        url = f"{self.base_url}/{self.account_id}/media"
        
        params = {
            'media_type': 'REELS',
            'video_url': video_url,
            'caption': caption,
            'access_token': self.access_token
        }
        
        if cover_url:
            params['cover_url'] = cover_url
        
        print(f"[INSTAGRAM] Creating media container...")
        response = requests.post(url, params=params)
        
        if response.status_code == 200:
            container_id = response.json().get('id')
            print(f"[INSTAGRAM] ✓ Container created: {container_id}")
            return container_id
        else:
            print(f"[INSTAGRAM] ✗ Container creation failed: {response.text}")
            return None
    
    def _check_upload_status(self, container_id, max_attempts=30):
        """Check if video upload is complete"""
        url = f"{self.base_url}/{container_id}"
        params = {
            'fields': 'status_code',
            'access_token': self.access_token
        }
        
        print(f"[INSTAGRAM] Checking upload status...")
        
        for attempt in range(max_attempts):
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                status = response.json().get('status_code')
                print(f"[INSTAGRAM] Status: {status} (attempt {attempt + 1}/{max_attempts})")
                
                if status == "FINISHED":
                    return status
                elif status == "ERROR":
                    return status
                
                time.sleep(5)  # Wait 5 seconds before next check
            else:
                print(f"[INSTAGRAM] Status check failed: {response.text}")
                return "ERROR"
        
        return "TIMEOUT"
    
    def _publish_media(self, container_id):
        """Publish the media container"""
        url = f"{self.base_url}/{self.account_id}/media_publish"
        params = {
            'creation_id': container_id,
            'access_token': self.access_token
        }
        
        print(f"[INSTAGRAM] Publishing media...")
        response = requests.post(url, params=params)
        
        if response.status_code == 200:
            media_id = response.json().get('id')
            return media_id
        else:
            print(f"[INSTAGRAM] ✗ Publish failed: {response.text}")
            return None
    
    def _get_permalink(self, media_id):
        """Get permalink URL for the posted media"""
        url = f"{self.base_url}/{media_id}"
        params = {
            'fields': 'permalink',
            'access_token': self.access_token
        }
        
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            return response.json().get('permalink')
        return None
    
    def get_account_info(self):
        """Get Instagram account information"""
        url = f"{self.base_url}/{self.account_id}"
        params = {
            'fields': 'username,followers_count,media_count',
            'access_token': self.access_token
        }
        
        response = requests.get(url, params=params)
        
        if response.status_code == 200:
            return response.json()
        return None


# Example usage
if __name__ == "__main__":
    # Test the Instagram poster
    from dotenv import load_dotenv
    load_dotenv()
    
    try:
        poster = InstagramPoster()
        
        # Get account info
        info = poster.get_account_info()
        if info:
            print(f"\n✓ Connected to Instagram account: @{info.get('username')}")
            print(f"  Followers: {info.get('followers_count')}")
            print(f"  Posts: {info.get('media_count')}")
        
        # Example: Post a reel
        # result = poster.upload_video(
        #     video_url="https://your-server.com/media/videos/reel.mp4",
        #     caption="🎬 AI-generated reel! #AIart #Reels"
        # )
        # print(result)
        
    except ValueError as e:
        print(f"\n✗ Setup required: {e}")
        print("\nTo use Instagram posting:")
        print("1. Create a Facebook App: https://developers.facebook.com/apps/")
        print("2. Add Instagram Graph API")
        print("3. Get access token with instagram_content_publish permission")
        print("4. Add to .env file:")
        print("   INSTAGRAM_ACCESS_TOKEN=your_token_here")
        print("   INSTAGRAM_ACCOUNT_ID=your_account_id_here")
