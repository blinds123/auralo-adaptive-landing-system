"""
AI-powered image generation for product visuals and testimonials.
"""

import openai
from typing import List, Dict, Any, Optional
import asyncio
import base64
from PIL import Image
import io
import httpx


class ImageGenerator:
    """
    Generates product images, testimonials, and marketing visuals using AI.
    """
    
    def __init__(self, openai_api_key: str, replicate_token: Optional[str] = None):
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        self.replicate_token = replicate_token
        self.client = httpx.AsyncClient(timeout=60.0)
    
    async def generate_product_images(self, product_info: Dict[str, Any], count: int = 6) -> List[Dict]:
        """
        Generate product images using DALL-E 3.
        
        Args:
            product_info: Product details for generation
            count: Number of images to generate
            
        Returns:
            List of generated images with metadata
        """
        images = []
        product_name = product_info.get("product_name", "product")
        features = ", ".join(product_info.get("features", []))
        
        prompts = [
            f"Professional product photography of {product_name}, {features}, white background, studio lighting, high resolution, commercial quality",
            f"{product_name} lifestyle shot, being used in natural setting, {features}, warm lighting, professional photography",
            f"Close-up detail shot of {product_name}, showing quality and craftsmanship, macro lens, professional product photography",
            f"{product_name} in elegant setting, luxury presentation, {features}, magazine quality photography",
            f"Multiple angles of {product_name}, product showcase, clean minimal background, e-commerce photography",
            f"{product_name} with complementary items, styled flat lay, Instagram aesthetic, professional photography"
        ]
        
        for i, prompt in enumerate(prompts[:count]):
            try:
                response = self.openai_client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size="1024x1024",
                    quality="hd",
                    n=1
                )
                
                images.append({
                    "url": response.data[0].url,
                    "prompt": prompt,
                    "type": "product",
                    "index": i
                })
                
                # Rate limiting
                await asyncio.sleep(1)
                
            except Exception as e:
                print(f"Error generating product image {i}: {e}")
                continue
        
        return images
    
    async def generate_testimonial_photos(self, count: int = 16) -> List[Dict]:
        """
        Generate diverse testimonial photos for social proof.
        
        Args:
            count: Number of testimonial photos (10 TikTok + 6 Trustpilot)
            
        Returns:
            List of testimonial images with metadata
        """
        testimonials = []
        
        # TikTok-style testimonials (10)
        tiktok_personas = [
            {"age": 22, "gender": "female", "style": "trendy gen-z", "name": "Emma"},
            {"age": 28, "gender": "male", "style": "casual millennial", "name": "Jake"},
            {"age": 25, "gender": "female", "style": "fitness enthusiast", "name": "Sarah"},
            {"age": 30, "gender": "male", "style": "tech professional", "name": "Michael"},
            {"age": 24, "gender": "female", "style": "creative artist", "name": "Luna"},
            {"age": 27, "gender": "male", "style": "outdoor adventurer", "name": "Alex"},
            {"age": 23, "gender": "female", "style": "college student", "name": "Zoe"},
            {"age": 29, "gender": "male", "style": "urban professional", "name": "David"},
            {"age": 26, "gender": "female", "style": "wellness influencer", "name": "Maya"},
            {"age": 31, "gender": "male", "style": "family man", "name": "Chris"}
        ]
        
        for persona in tiktok_personas:
            prompt = f"Selfie photo of {persona['age']} year old {persona['gender']}, {persona['style']}, " \
                    f"natural lighting, authentic expression, holding phone for selfie, TikTok style photo, " \
                    f"casual and relatable, ring light effect, genuine smile"
            
            try:
                response = self.openai_client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size="1024x1024",
                    quality="standard",
                    n=1
                )
                
                testimonials.append({
                    "url": response.data[0].url,
                    "type": "tiktok",
                    "persona": persona,
                    "prompt": prompt
                })
                
                await asyncio.sleep(1)
                
            except Exception as e:
                print(f"Error generating TikTok testimonial: {e}")
                continue
        
        # Trustpilot-style testimonials (6)
        trustpilot_personas = [
            {"age": 35, "gender": "female", "title": "Business Owner", "name": "Jennifer Smith"},
            {"age": 42, "gender": "male", "title": "CEO", "name": "Robert Johnson"},
            {"age": 38, "gender": "female", "title": "Marketing Director", "name": "Lisa Chen"},
            {"age": 45, "gender": "male", "title": "Consultant", "name": "James Wilson"},
            {"age": 33, "gender": "female", "title": "Designer", "name": "Amanda Taylor"},
            {"age": 40, "gender": "male", "title": "Engineer", "name": "Daniel Martinez"}
        ]
        
        for persona in trustpilot_personas:
            prompt = f"Professional headshot of {persona['age']} year old {persona['gender']}, " \
                    f"business casual attire, confident expression, LinkedIn quality photo, " \
                    f"clean background, trustworthy appearance, professional portrait"
            
            try:
                response = self.openai_client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size="1024x1024",
                    quality="standard",
                    n=1
                )
                
                testimonials.append({
                    "url": response.data[0].url,
                    "type": "trustpilot",
                    "persona": persona,
                    "prompt": prompt
                })
                
                await asyncio.sleep(1)
                
            except Exception as e:
                print(f"Error generating Trustpilot testimonial: {e}")
                continue
        
        return testimonials
    
    async def generate_story_carousel(self, product_info: Dict[str, Any]) -> List[Dict]:
        """
        Generate 7-slide story carousel following Hook-Story-Offer framework.
        
        Args:
            product_info: Product details for story generation
            
        Returns:
            List of story slide images
        """
        product_name = product_info.get("product_name", "product")
        
        story_prompts = [
            # Slide 1: Hook
            f"Bold graphic design with text overlay: 'What if you could get {product_name} for 80% less?', " \
            "vibrant colors, attention-grabbing, Instagram story aesthetic",
            
            # Slide 2: Problem
            f"Visual representation of customer frustration with overpriced products, " \
            "emotional illustration, relatable scenario, modern graphic design",
            
            # Slide 3: Discovery
            f"Eureka moment illustration, lightbulb metaphor, discovering the solution, " \
            "positive energy, breakthrough visualization",
            
            # Slide 4: Journey
            f"Timeline or path visualization showing product development journey, " \
            "milestone markers, progress illustration, professional infographic",
            
            # Slide 5: Solution
            f"Hero shot of {product_name} as the perfect solution, " \
            "spotlight effect, premium presentation, problem-solver visualization",
            
            # Slide 6: Transformation
            f"Before and after visualization, customer success story, " \
            "happiness and satisfaction, lifestyle improvement illustration",
            
            # Slide 7: CTA
            f"Urgent call-to-action design: 'Only 47 left - Get yours now!', " \
            "countdown timer visual, scarcity emphasis, action-oriented design"
        ]
        
        slides = []
        for i, prompt in enumerate(story_prompts):
            try:
                response = self.openai_client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size="1024x1024",
                    quality="standard",
                    n=1
                )
                
                slides.append({
                    "url": response.data[0].url,
                    "slide_number": i + 1,
                    "type": "story",
                    "prompt": prompt
                })
                
                await asyncio.sleep(1)
                
            except Exception as e:
                print(f"Error generating story slide {i+1}: {e}")
                continue
        
        return slides
    
    async def optimize_image(self, image_url: str, max_size_kb: int = 50) -> bytes:
        """
        Optimize image for web performance.
        
        Args:
            image_url: URL of image to optimize
            max_size_kb: Maximum file size in KB
            
        Returns:
            Optimized image bytes
        """
        # Download image
        response = await self.client.get(image_url)
        img = Image.open(io.BytesIO(response.content))
        
        # Convert to RGB if necessary
        if img.mode in ('RGBA', 'P'):
            img = img.convert('RGB')
        
        # Optimize
        output = io.BytesIO()
        quality = 85
        
        while quality > 20:
            output.seek(0)
            output.truncate()
            img.save(output, format='JPEG', quality=quality, optimize=True)
            
            if output.tell() <= max_size_kb * 1024:
                break
            
            quality -= 5
        
        output.seek(0)
        return output.read()