"""
Intelligent content parser using GPT-5 for competitor analysis.
"""

from typing import Dict, Any, List, Optional
from bs4 import BeautifulSoup
import openai
import json
import re


class IntelligentParser:
    """
    Parses competitor content using AI to extract insights.
    """
    
    def __init__(self, openai_api_key: str, model: str = "gpt-4-turbo-preview"):
        self.client = openai.OpenAI(api_key=openai_api_key)
        self.model = model
    
    def extract_product_info(self, html_content: str) -> Dict[str, Any]:
        """
        Extract product information from HTML content.
        
        Args:
            html_content: Raw HTML content
            
        Returns:
            Structured product information
        """
        soup = BeautifulSoup(html_content, 'lxml')
        
        # Remove scripts and styles
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text content
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Extract with GPT
        prompt = f"""
        Analyze this product page content and extract:
        1. Product name and category
        2. Price points (original, sale, variations)
        3. Key features and benefits
        4. Target audience
        5. Unique selling propositions
        6. Shipping and delivery info
        7. Guarantee or return policy
        8. Scarcity or urgency elements
        9. Social proof (reviews, testimonials)
        10. Weaknesses or areas for improvement
        
        Content: {text[:8000]}
        
        Return as JSON with these exact keys:
        {{
            "product_name": "",
            "category": "",
            "prices": {{"original": 0, "sale": 0, "currency": ""}},
            "features": [],
            "target_audience": "",
            "usp": [],
            "shipping": "",
            "guarantee": "",
            "urgency": "",
            "social_proof": [],
            "weaknesses": []
        }}
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert e-commerce analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        return json.loads(response.choices[0].message.content)
    
    def analyze_psychology(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze psychological triggers used by competitor.
        
        Args:
            content: Parsed product information
            
        Returns:
            Psychological analysis
        """
        prompt = f"""
        Analyze the psychological triggers and persuasion techniques in this product:
        {json.dumps(content, indent=2)}
        
        Identify:
        1. Cialdini's principles used (reciprocity, commitment, social proof, authority, liking, scarcity, unity)
        2. Emotional triggers
        3. Cognitive biases exploited
        4. Trust-building elements
        5. Fear/desire balance
        6. Missing psychological elements that could improve conversion
        
        Return as JSON with scores (0-10) and recommendations.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are an expert in conversion psychology."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            response_format={"type": "json_object"}
        )
        
        return json.loads(response.choices[0].message.content)
    
    def identify_opportunities(self, product_info: Dict, psychology: Dict) -> List[Dict]:
        """
        Identify improvement opportunities.
        
        Args:
            product_info: Extracted product information
            psychology: Psychological analysis
            
        Returns:
            List of opportunities with expected impact
        """
        prompt = f"""
        Based on this competitor analysis, identify the top 10 opportunities to create a better landing page:
        
        Product Info: {json.dumps(product_info, indent=2)}
        Psychology Analysis: {json.dumps(psychology, indent=2)}
        
        For each opportunity, provide:
        1. Specific improvement
        2. Implementation method
        3. Expected conversion lift (%)
        4. Priority (high/medium/low)
        5. Effort required (hours)
        
        Return as JSON array of opportunities.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a conversion optimization expert."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        return result.get("opportunities", [])