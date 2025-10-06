from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
import threading

from .models import Story, Scene, Reel
from .services import StoryGeneratorService, ImageGeneratorService, VideoCompilerService, AIVideoGeneratorService, AudioGeneratorService


def index(request):
    """Main page view (old - redirects to home)"""
    return redirect('generator:home')

def home(request):
    """New landing page with search/input only"""
    recent_stories = Story.objects.filter(status='completed').order_by('-created_at')[:6]
    return render(request, 'simple_home.html', {'recent_stories': recent_stories})

def gallery(request):
    """Gallery page showing all completed reels"""
    reels = Reel.objects.filter(status='completed').select_related('story').order_by('-created_at')[:50]
    return render(request, 'gallery.html', {'reels': reels})

def processing(request, story_id):
    """Processing page - shows real-time progress"""
    story = get_object_or_404(Story, id=story_id)
    return render(request, 'processing.html', {'story_id': story_id, 'story': story})

def result(request, story_id):
    """Result page - shows final reel"""
    story = get_object_or_404(Story, id=story_id)
    reel = get_object_or_404(Reel, story=story)
    scenes = story.scenes.all().order_by('scene_number')
    
    context = {
        'story': story,
        'reel': reel,
        'scenes': scenes
    }
    return render(request, 'result_new.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def create_reel(request):
    """API endpoint to create a new reel from a theme"""
    try:
        data = json.loads(request.body)
        theme = data.get('theme', '').strip()
        
        if not theme:
            return JsonResponse({'error': 'Theme is required'}, status=400)
        
        # Create story object
        story = Story.objects.create(
            theme=theme,
            status='pending'
        )
        
        # Start background processing
        thread = threading.Thread(target=process_reel_creation, args=(story.id,))
        thread.daemon = True
        thread.start()
        
        return JsonResponse({
            'success': True,
            'story_id': story.id,
            'message': 'Reel creation started'
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def process_reel_creation(story_id: int):
    """Background task to process reel creation"""
    story = None
    try:
        story = Story.objects.get(id=story_id)
        story.status = 'generating'
        story.save()
        
        # Step 1: Generate story
        print(f"\n[STORY] Generating story for theme: {story.theme}")
        story_service = StoryGeneratorService()
        title, content, scenes_data = story_service.generate_story(story.theme)
        
        print(f"[STORY] Title: {title}")
        print(f"[STORY] Content length: {len(content)} chars")
        print(f"[STORY] Scenes generated: {len(scenes_data)}")
        
        story.title = title
        story.content = content
        story.save()
        
        # Step 2: Create scene objects
        scene_objects = []
        print(f"\n[SCENES] Creating {len(scenes_data)} scene objects...")
        for scene_data in scenes_data:
            print(f"[SCENES] Scene {scene_data['scene_number']}: {scene_data['description'][:50]}...")
            scene = Scene.objects.create(
                story=story,
                scene_number=scene_data['scene_number'],
                description=scene_data['description'],
                visual_prompt=scene_data['visual_prompt']
            )
            scene_objects.append(scene)
        
        print(f"[SCENES] ✓ Created {len(scene_objects)} scenes in database")
        
        # Step 3: Generate ONE complete AI video for the entire story
        video_gen_service = AIVideoGeneratorService()
        use_ai_videos = video_gen_service.can_generate_videos()
        
        print(f"\n[DEBUG] Replicate API token present: {bool(video_gen_service.api_token)}")
        print(f"[DEBUG] Can generate videos: {use_ai_videos}")
        
        if use_ai_videos:
            print(f"\n{'='*60}")
            print(f"[AI VIDEO] GENERATING COMPLETE AI VIDEO (24 seconds)")
            print(f"{'='*60}\n")
            
            # Create a comprehensive prompt from the story
            full_story_prompt = f"{title}. {content[:500]}. "
            full_story_prompt += "Visual scenes: " + ", ".join([
                f"{scene.description}" for scene in scene_objects[:5]  # Use first 5 scenes for prompt
            ])
            
            # Generate complete AI video (2 clips x 12s = 24 seconds)
            ai_video_path = video_gen_service.generate_full_story_video(
                story_prompt=full_story_prompt,
                story_id=story.id,
                duration=24  # 24 seconds (2 clips of 12s each - within token limits)
            )
            
            if ai_video_path:
                print(f"\n[AI VIDEO] ✓✓✓ SUCCESS! Complete AI video generated!")
                print(f"[AI VIDEO] Path: {ai_video_path}")
                
                # Store the video path in the first scene (we'll use it as the main video)
                if scene_objects:
                    scene_objects[0].image_path = ai_video_path
                    scene_objects[0].save()
                    print(f"[AI VIDEO] ✓ Video stored in database")
            else:
                print(f"\n[AI VIDEO] ✗ Video generation failed, falling back to images...")
                # Fallback to image generation
                image_service = ImageGeneratorService()
                for scene in scene_objects:
                    try:
                        image_path = image_service.generate_image(scene.visual_prompt, scene.id)
                        if image_path:
                            scene.image_path = image_path
                            scene.save()
                    except:
                        pass
        else:
            # Original image generation code
            print(f"\n[IMAGE GENERATION] Starting for {len(scene_objects)} scenes...")
            image_service = ImageGeneratorService()
            
            for scene in scene_objects:
                try:
                    print(f"[IMAGE] Generating for scene {scene.scene_number}: {scene.visual_prompt[:50]}...")
                    image_path = image_service.generate_image(scene.visual_prompt, scene.id)
                    
                    if image_path:
                        scene.image_path = image_path
                        scene.save()
                        print(f"[IMAGE] ✓ Scene {scene.scene_number} saved: {image_path}")
                    else:
                        print(f"[IMAGE] ✗ Scene {scene.scene_number} returned None - forcing placeholder")
                        image_path = image_service._create_placeholder_image(scene.visual_prompt, scene.id)
                        if image_path:
                            scene.image_path = image_path
                            scene.save()
                            print(f"[IMAGE] ✓ Placeholder created: {image_path}")
                except Exception as e:
                    print(f"[IMAGE] ✗ Error for scene {scene.id}: {str(e)}")
                    try:
                        image_path = image_service._create_placeholder_image(scene.visual_prompt, scene.id)
                        if image_path:
                            scene.image_path = image_path
                            scene.save()
                            print(f"[IMAGE] ✓ Fallback placeholder created")
                    except Exception as e2:
                        print(f"[IMAGE] ✗ Fallback also failed: {str(e2)}")
        
        story.status = 'completed'
        story.save()
        
        # Step 4: Create reel object
        reel = Reel.objects.create(story=story, status='processing')
        
        try:
            # Check if we have an AI-generated video
            if use_ai_videos and scene_objects and scene_objects[0].image_path:
                ai_video_path = scene_objects[0].image_path
                
                # Check if it's a video file (not an image)
                if ai_video_path.endswith('.mp4'):
                    print(f"\n[REEL] Using AI-generated video directly!")
                    print(f"[REEL] Video path: {ai_video_path}")
                    
                    # Add audio to the video
                    print(f"\n{'='*60}")
                    print(f"[AUDIO] ADDING SOUND TO VIDEO")
                    print(f"{'='*60}\n")
                    
                    try:
                        audio_service = AudioGeneratorService()
                        
                        # Collect scene descriptions for visual analysis
                        scene_descriptions = [scene.visual_prompt for scene in scene_objects]
                        
                        # Generate visual-based professional background music ONLY
                        print(f"[AUDIO] Generating professional background music based on visuals...")
                        visual_audio_path = audio_service.generate_visual_based_audio(
                            scene_descriptions,
                            24,  # 24 seconds to match video duration
                            story.id
                        )
                        
                        # Use visual-based audio as background
                        if visual_audio_path:
                            music_path = visual_audio_path
                            print(f"[AUDIO] Using professional visual-based music")
                        else:
                            music_path = audio_service.get_background_music(story.theme, 36)
                            print(f"[AUDIO] Using theme-based music")
                        
                        # Add ONLY background music to video (NO narration/speaking)
                        video_with_audio = audio_service.add_audio_to_video(
                            ai_video_path,
                            narration_path=None,  # NO NARRATION - music only!
                            music_path=music_path,
                            story_id=story.id
                        )
                        
                        if video_with_audio:
                            ai_video_path = video_with_audio
                            print(f"[AUDIO] ✓ Audio added successfully!")
                        else:
                            print(f"[AUDIO] Using video without audio")
                            
                    except Exception as e:
                        print(f"[AUDIO] Audio generation failed: {e}")
                        print(f"[Audio] Continuing with video only")
                    
                    # Use the AI video directly - no compilation needed!
                    reel.video_path = ai_video_path
                    reel.duration = 24  # We generated 24 seconds (2x12s clips)
                    
                    # Create thumbnail from the AI video
                    try:
                        video_service = VideoCompilerService()
                        thumbnail_path = video_service.create_thumbnail(ai_video_path, story.id)
                        reel.thumbnail_path = thumbnail_path
                    except:
                        print(f"[REEL] Thumbnail creation failed (optional)")
                    
                    reel.status = 'completed'
                    reel.save()
                    print(f"\n{'='*60}")
                    print(f"[REEL] ✓✓✓ COMPLETE AI VIDEO REEL READY!")
                    print(f"[REEL] Duration: 24 seconds (2 clips)")
                    print(f"[REEL] Resolution: 480p")
                    print(f"[REEL] Audio: Professional background music only")
                    print(f"[REEL] Type: Full AI-generated video with music")
                    print(f"{'='*60}\n")
                else:
                    # It's images, compile them
                    print(f"\n[REEL] Compiling image slideshow...")
                    video_service = VideoCompilerService()
                    scenes_for_video = []
                    
                    for scene in scene_objects:
                        if scene.image_path:
                            scenes_for_video.append({
                                'image_path': scene.image_path,
                                'description': scene.description,
                                'duration': scene.duration
                            })
                    
                    if scenes_for_video:
                        video_path, duration = video_service.compile_reel(scenes_for_video, story.id)
                        reel.video_path = video_path
                        reel.duration = duration
                        thumbnail_path = video_service.create_thumbnail(video_path, story.id)
                        reel.thumbnail_path = thumbnail_path
                        reel.status = 'completed'
                        reel.save()
                        print(f"[REEL] ✓ Slideshow compiled")
                    else:
                        reel.status = 'failed'
                        reel.error_message = 'No valid images to compile'
                        reel.save()
            else:
                # No AI video, compile images
                print(f"\n[REEL] Compiling image slideshow...")
                video_service = VideoCompilerService()
                scenes_for_video = []
                
                for scene in scene_objects:
                    if scene.image_path:
                        scenes_for_video.append({
                            'image_path': scene.image_path,
                            'description': scene.description,
                            'duration': scene.duration
                        })
                
                if scenes_for_video:
                    video_path, duration = video_service.compile_reel(scenes_for_video, story.id)
                    reel.video_path = video_path
                    reel.duration = duration
                    thumbnail_path = video_service.create_thumbnail(video_path, story.id)
                    reel.thumbnail_path = thumbnail_path
                    reel.status = 'completed'
                    reel.save()
                    print(f"[REEL] ✓ Slideshow compiled")
                else:
                    reel.status = 'failed'
                    reel.error_message = 'No valid images to compile'
                    reel.save()
                
        except Exception as e:
            reel.status = 'failed'
            reel.error_message = str(e)
            reel.save()
            print(f"[REEL] Error: {str(e)}")
            import traceback
            traceback.print_exc()
        
    except Exception as e:
        if story:
            story.status = 'failed'
            story.error_message = str(e)
            story.save()
        print(f"Error in reel creation: {str(e)}")


@require_http_methods(["GET"])
def get_story_status(request, story_id):
    """Get the status of a story/reel creation"""
    try:
        story = get_object_or_404(Story, id=story_id)
        
        response_data = {
            'id': story.id,
            'theme': story.theme,
            'title': story.title,
            'status': story.status,
            'content': story.content,
            'error_message': story.error_message,
            'created_at': story.created_at.isoformat(),
        }
        
        # Add scenes if available
        if story.status in ['completed', 'generating']:
            scenes = []
            for scene in story.scenes.all():
                scenes.append({
                    'scene_number': scene.scene_number,
                    'description': scene.description,
                    'image_path': f'/media/{scene.image_path}' if scene.image_path else None,
                })
            response_data['scenes'] = scenes
        
        # Add reel info if available
        try:
            reel = story.reel
            response_data['reel'] = {
                'status': reel.status,
                'video_path': f'/media/{reel.video_path}' if reel.video_path else None,
                'thumbnail_path': f'/media/{reel.thumbnail_path}' if reel.thumbnail_path else None,
                'duration': reel.duration,
                'error_message': reel.error_message,
            }
        except Reel.DoesNotExist:
            response_data['reel'] = None
        
        return JsonResponse(response_data)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@require_http_methods(["GET"])
def list_reels(request):
    """List all completed reels"""
    try:
        reels = Reel.objects.filter(status='completed').select_related('story')[:20]
        
        reels_data = []
        for reel in reels:
            reels_data.append({
                'id': reel.id,
                'story_id': reel.story.id,
                'theme': reel.story.theme,
                'title': reel.story.title,
                'video_path': f'/media/{reel.video_path}' if reel.video_path else None,
                'thumbnail_path': f'/media/{reel.thumbnail_path}' if reel.thumbnail_path else None,
                'duration': reel.duration,
                'created_at': reel.created_at.isoformat(),
            })
        
        return JsonResponse({'reels': reels_data})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@require_http_methods(["GET"])
def view_reel(request, story_id):
    """View a specific reel"""
    try:
        story = get_object_or_404(Story, id=story_id)
        reel = get_object_or_404(Reel, story=story)
        
        context = {
            'story': story,
            'reel': reel,
            'scenes': story.scenes.all()
        }
        
        return render(request, 'view_reel.html', context)
        
    except Exception as e:
        return render(request, 'error.html', {'error': str(e)})
