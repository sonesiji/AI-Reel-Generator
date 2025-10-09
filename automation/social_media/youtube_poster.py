"""
YouTube Shorts Auto-Poster
Uses YouTube Data API v3 to automatically upload shorts
"""

import os
import pickle
from pathlib import Path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError


class YouTubePoster:
    """
    Post videos to YouTube Shorts using YouTube Data API v3
    
    Requirements:
    1. Google Cloud Project with YouTube Data API v3 enabled
    2. OAuth 2.0 credentials (client_secrets.json)
    3. Scopes: youtube.upload, youtube.readonly
    
    Setup Guide: https://developers.google.com/youtube/v3/getting-started
    """
    
    SCOPES = ['https://www.googleapis.com/auth/youtube.upload',
              'https://www.googleapis.com/auth/youtube.readonly']
    
    def __init__(self, credentials_file='client_secrets.json', token_file='youtube_token.pickle'):
        """
        Initialize YouTube poster
        
        Args:
            credentials_file: Path to OAuth client secrets JSON
            token_file: Path to save/load authentication token
        """
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.youtube = None
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate with YouTube API"""
        creds = None
        
        # Load existing token
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)
        
        # Refresh or get new token
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("[YOUTUBE] Refreshing access token...")
                creds.refresh(Request())
            else:
                if not os.path.exists(self.credentials_file):
                    raise FileNotFoundError(
                        f"Credentials file not found: {self.credentials_file}\n"
                        "Download from: https://console.cloud.google.com/apis/credentials"
                    )
                
                print("[YOUTUBE] Starting OAuth flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, self.SCOPES
                )
                creds = flow.run_local_server(port=0)
            
            # Save token
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)
            print("[YOUTUBE] ✓ Authentication successful")
        
        self.youtube = build('youtube', 'v3', credentials=creds)
    
    def upload_video(self, video_path, title, description, tags=None, category_id='22', 
                    privacy_status='public', is_short=True):
        """
        Upload video to YouTube as a Short
        
        Args:
            video_path: Path to video file
            title: Video title (max 100 chars for Shorts)
            description: Video description (add #Shorts for Shorts feed)
            tags: List of tags
            category_id: YouTube category (22 = People & Blogs)
            privacy_status: 'public', 'private', or 'unlisted'
            is_short: Whether to mark as YouTube Short
            
        Returns:
            dict: Response with video ID and URL
        """
        try:
            print(f"\n[YOUTUBE] Starting upload process...")
            print(f"[YOUTUBE] Video: {video_path}")
            print(f"[YOUTUBE] Title: {title}")
            
            # Ensure #Shorts is in description for Shorts feed
            if is_short and '#Shorts' not in description and '#shorts' not in description:
                description = f"{description}\n\n#Shorts"
            
            # Prepare video metadata
            body = {
                'snippet': {
                    'title': title[:100],  # Max 100 chars for Shorts
                    'description': description,
                    'tags': tags or ['AI', 'Shorts', 'AIGenerated'],
                    'categoryId': category_id
                },
                'status': {
                    'privacyStatus': privacy_status,
                    'selfDeclaredMadeForKids': False
                }
            }
            
            # Create media upload
            media = MediaFileUpload(
                video_path,
                mimetype='video/mp4',
                resumable=True,
                chunksize=1024*1024  # 1MB chunks
            )
            
            # Execute upload
            print(f"[YOUTUBE] Uploading video...")
            request = self.youtube.videos().insert(
                part='snippet,status',
                body=body,
                media_body=media
            )
            
            response = None
            while response is None:
                status, response = request.next_chunk()
                if status:
                    progress = int(status.progress() * 100)
                    print(f"[YOUTUBE] Upload progress: {progress}%")
            
            video_id = response['id']
            video_url = f"https://www.youtube.com/shorts/{video_id}"
            
            print(f"[YOUTUBE] ✓ Successfully uploaded!")
            print(f"[YOUTUBE] Video ID: {video_id}")
            print(f"[YOUTUBE] URL: {video_url}")
            
            return {
                'success': True,
                'video_id': video_id,
                'url': video_url,
                'response': response
            }
            
        except HttpError as e:
            print(f"[YOUTUBE] ✗ HTTP Error: {e.resp.status} - {e.content}")
            return {
                'success': False,
                'error': f"HTTP {e.resp.status}: {e.content}"
            }
        except Exception as e:
            print(f"[YOUTUBE] ✗ Error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_channel_info(self):
        """Get authenticated channel information"""
        try:
            request = self.youtube.channels().list(
                part='snippet,statistics',
                mine=True
            )
            response = request.execute()
            
            if response['items']:
                channel = response['items'][0]
                return {
                    'title': channel['snippet']['title'],
                    'subscribers': channel['statistics'].get('subscriberCount', 'Hidden'),
                    'videos': channel['statistics']['videoCount'],
                    'views': channel['statistics']['viewCount']
                }
            return None
            
        except HttpError as e:
            print(f"[YOUTUBE] Error getting channel info: {e}")
            return None
    
    def list_my_videos(self, max_results=10):
        """List recent videos from authenticated channel"""
        try:
            request = self.youtube.search().list(
                part='snippet',
                forMine=True,
                type='video',
                maxResults=max_results,
                order='date'
            )
            response = request.execute()
            
            videos = []
            for item in response.get('items', []):
                videos.append({
                    'id': item['id']['videoId'],
                    'title': item['snippet']['title'],
                    'published': item['snippet']['publishedAt'],
                    'url': f"https://www.youtube.com/watch?v={item['id']['videoId']}"
                })
            
            return videos
            
        except HttpError as e:
            print(f"[YOUTUBE] Error listing videos: {e}")
            return []
    
    def delete_video(self, video_id):
        """Delete a video by ID"""
        try:
            self.youtube.videos().delete(id=video_id).execute()
            print(f"[YOUTUBE] ✓ Video {video_id} deleted")
            return True
        except HttpError as e:
            print(f"[YOUTUBE] Error deleting video: {e}")
            return False


# Example usage
if __name__ == "__main__":
    try:
        poster = YouTubePoster()
        
        # Get channel info
        info = poster.get_channel_info()
        if info:
            print(f"\n✓ Connected to YouTube channel: {info['title']}")
            print(f"  Subscribers: {info['subscribers']}")
            print(f"  Videos: {info['videos']}")
            print(f"  Total Views: {info['views']}")
        
        # Example: Upload a short
        # result = poster.upload_video(
        #     video_path="path/to/video.mp4",
        #     title="AI-Generated Short 🤖",
        #     description="Amazing AI-generated content! #Shorts #AI",
        #     tags=['AI', 'Shorts', 'AIGenerated', 'Technology'],
        #     privacy_status='public',
        #     is_short=True
        # )
        # print(result)
        
    except FileNotFoundError as e:
        print(f"\n✗ Setup required: {e}")
        print("\nTo use YouTube posting:")
        print("1. Create Google Cloud Project: https://console.cloud.google.com/")
        print("2. Enable YouTube Data API v3")
        print("3. Create OAuth 2.0 credentials")
        print("4. Download client_secrets.json to project root")
        print("5. Run this script to authenticate")
    except Exception as e:
        print(f"\n✗ Error: {e}")
