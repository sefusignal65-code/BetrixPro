from openai import OpenAI
from typing import Optional, List, Dict, Any
import random
from src.config import OPENAI_API_KEY, PERSONAS, BETTING_JOKES, MEME_TEMPLATES

class AIService:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
    
    def get_response(self, message: str, persona: str = "casual", context: Optional[List[Dict[str, Any]]] = None, language: str = "en") -> str:
        if persona not in PERSONAS:
            persona = "casual"
        
        persona_info = PERSONAS[persona]
        system_prompt = persona_info["system_prompt"]
        
        language_instructions = {
            "en": "",
            "es": " Always respond in Spanish.",
            "pt": " Always respond in Portuguese.",
            "fr": " Always respond in French."
        }
        
        system_prompt += language_instructions.get(language, "")
        
        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": system_prompt}
        ]
        
        if context:
            messages.extend(context)
        
        messages.append({"role": "user", "content": message})
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            return content if content else "I couldn't generate a response. Please try again."
        except Exception as e:
            return f"Sorry, I'm having trouble connecting to my AI brain right now. Error: {str(e)}"
    
    def analyze_match(self, match_info: Dict, persona: str = "expert", language: str = "en") -> str:
        prompt = f"""Analyze this upcoming match and provide betting insights:
        
League: {match_info.get('league', 'N/A')}
Match: {match_info.get('home_team', 'Home')} vs {match_info.get('away_team', 'Away')}
Kickoff: {match_info.get('kickoff', 'TBD')}
Odds - Home: {match_info['odds']['home']}, Draw: {match_info['odds']['draw']}, Away: {match_info['odds']['away']}

Provide:
1. Match prediction
2. Best betting value
3. Risk assessment
4. Alternative bets to consider"""

        return self.get_response(prompt, persona, language=language)
    
    def generate_betting_tip(self, sport: str = "football", persona: str = "expert", language: str = "en") -> str:
        prompt = f"Give me a hot betting tip for {sport} today. Include the match, your prediction, and why you think it's a good bet."
        return self.get_response(prompt, persona, language=language)
    
    def get_meme_response(self, topic: str, language: str = "en") -> str:
        prompt = f"Create a funny meme-style response about {topic} in sports betting. Use emojis and internet slang."
        return self.get_response(prompt, "meme", language=language)
    
    def get_random_joke(self) -> str:
        """Get a random sports betting joke"""
        return random.choice(BETTING_JOKES)
    
    def get_random_meme(self) -> str:
        """Get a random sports betting meme"""
        return random.choice(MEME_TEMPLATES)
    
    def generate_custom_joke(self, topic: str = "sports betting", language: str = "en") -> str:
        """Generate a custom AI joke about sports betting"""
        prompt = f"Tell me a hilarious, short joke about {topic}. Make it relatable to bettors. Keep it under 50 words and use emojis."
        return self.get_response(prompt, "meme", language=language)
    
    def generate_motivational_quote(self, language: str = "en") -> str:
        """Generate a motivational quote for bettors"""
        prompt = "Give me a motivational quote for sports bettors. Make it inspiring but also a bit funny. Add emojis."
        return self.get_response(prompt, "casual", language=language)
    
    def roast_user_bet(self, bet_description: str, language: str = "en") -> str:
        """Playfully roast a user's betting choice"""
        prompt = f"The user just told me they're betting on: {bet_description}. Give them a funny, playful roast about their choice. Keep it lighthearted and add betting advice. Use memes and emojis."
        return self.get_response(prompt, "meme", language=language)
    
    def generate_fun_fact(self, language: str = "en") -> str:
        """Generate a fun fact about sports or betting"""
        prompt = "Tell me an interesting, mind-blowing fun fact about sports, betting, or sports history. Make it entertaining and add emojis. Keep it under 100 words."
        return self.get_response(prompt, "casual", language=language)
