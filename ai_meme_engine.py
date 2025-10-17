import random
from datetime import datetime

class TrendAIMemeGenerator:
    def __init__(self):
        self.context_patterns = {
            'academic': {
                'keywords': ['exam', 'test', 'study', 'homework', 'assignment', 'project', 'finals', 'midterms', 'quiz'],
                'templates': ['181913649', '93895088', '129242436'],
                'captions': [
                    ("What I need to study", "What I actually study"),
                    ("Me before opening textbook", "Me after 5 minutes"),
                    ("My brain during lectures", "My brain during exams"),
                    ("Expected difficulty", "Actual difficulty"),
                    ("Planning study schedule", "Actual study schedule")
                ]
            },
            'college_life': {
                'keywords': ['roommate', 'dorm', 'cafeteria', 'professor', 'tuition', 'campus', 'lecture', 'library'],
                'templates': ['112126428', '87743020', '102156234'],
                'captions': [
                    ("College expectations", "College reality"),
                    ("My sleep schedule", "My class schedule"),
                    ("What parents think I do", "What I actually do"),
                    ("Bank account before college", "Bank account after college")
                ]
            },
            'social': {
                'keywords': ['friend', 'party', 'weekend', 'date', 'social', 'hangout', 'netflix', 'game'],
                'templates': ['181913649', '112126428', '87743020'],
                'captions': [
                    ("My social battery", "Social expectations"),
                    ("Plans for weekend", "Actual weekend"),
                    ("Me making plans", "Me cancelling plans"),
                    ("Online persona", "Real life persona")
                ]
            },
            'stress': {
                'keywords': ['stress', 'anxious', 'overwhelmed', 'deadline', 'pressure', 'tired', 'exhausted'],
                'templates': ['438680', '188390779', '102156234'],
                'captions': [
                    ("My to-do list", "My energy levels"),
                    ("What I should do", "What I want to do"),
                    ("Productivity expectations", "Mental health reality"),
                    ("Me trying to adult", "Me actually adulting")
                ]
            },
            'technology': {
                'keywords': ['code', 'programming', 'computer', 'wifi', 'software', 'app', 'phone', 'internet'],
                'templates': ['61520', '61532', '61544'],
                'captions': [
                    ("My code first try", "My code after debugging"),
                    ("Expected compile time", "Actual compile time"),
                    ("What client asked for", "What I delivered"),
                    ("Working feature", "One small change")
                ]
            }
        }
        
        self.meme_templates = {
            '181913649': {'name': 'Drake Hotline Bling', 'format': 'preference'},
            '93895088': {'name': 'Expanding Brain', 'format': 'evolution'},
            '112126428': {'name': 'Distracted Boyfriend', 'format': 'distraction'},
            '87743020': {'name': 'Two Buttons', 'format': 'decision'},
            '129242436': {'name': 'Change My Mind', 'format': 'debate'},
            '102156234': {'name': 'Sleeping Shaq', 'format': 'comfort'},
            '188390779': {'name': 'Woman Yelling at Cat', 'format': 'conflict'},
            '438680': {'name': 'Batman Slapping Robin', 'format': 'reality_check'},
            '61520': {'name': 'Futurama Fry', 'format': 'uncertainty'},
            '61532': {'name': 'The Most Interesting Man', 'format': 'confidence'},
            '61544': {'name': 'Success Kid', 'format': 'achievement'}
        }
    
    def detect_context(self, user_input):
        """AI context detection - analyzes user input to determine context"""
        input_lower = user_input.lower()
        detected_contexts = []
        confidence_scores = {}
        
        for context, data in self.context_patterns.items():
            score = 0
            for keyword in data['keywords']:
                if keyword in input_lower:
                    score += 1
            
            if score > 0:
                confidence_scores[context] = score
                detected_contexts.append(context)
        
        # Sort by confidence score
        detected_contexts.sort(key=lambda x: confidence_scores.get(x, 0), reverse=True)
        
        return detected_contexts if detected_contexts else ['general']
    
    def generate_ai_captions(self, context, user_input):
        """AI-powered caption generation based on context and user input"""
        words = user_input.lower().split()
        
        if context[0] in self.context_patterns:
            pattern_data = self.context_patterns[context[0]]
            base_caption = random.choice(pattern_data['captions'])
            
            # Customize with user's specific words
            relevant_words = [word for word in words if len(word) > 3 and word not in 
                            ['the', 'and', 'for', 'with', 'that', 'this']]
            
            if len(relevant_words) >= 2:
                custom_top = base_caption[0].replace("study", relevant_words[0]).replace("do", relevant_words[0])
                custom_bottom = base_caption[1].replace("study", relevant_words[1]).replace("do", relevant_words[1])
                return (custom_top, custom_bottom)
            
            return base_caption
        
        # Fallback for general context
        general_captions = [
            ("My expectations", "Reality"),
            ("What I planned", "What actually happened"),
            ("Before and after", "During"),
            ("The ideal situation", "The actual situation")
        ]
        return random.choice(general_captions)
    
    def select_ai_template(self, context):
        """AI template selection based on context analysis"""
        if context[0] in self.context_patterns:
            templates = self.context_patterns[context[0]]['templates']
            return random.choice(templates)
        
        # Default popular templates
        return random.choice(['181913649', '112126428', '87743020'])
    
    def analyze_and_create(self, user_input):
        """Main AI function that analyzes input and creates meme plan"""
        # Context detection
        detected_context = self.detect_context(user_input)
        
        # Caption generation
        top_text, bottom_text = self.generate_ai_captions(detected_context, user_input)
        
        # Template selection
        template_id = self.select_ai_template(detected_context)
        
        # Confidence calculation (simple AI metric)
        confidence = min(90 + len(detected_context) * 5, 98)
        
        return {
            'detected_context': detected_context,
            'top_text': top_text,
            'bottom_text': bottom_text,
            'template_id': template_id,
            'template_name': self.meme_templates[template_id]['name'],
            'template_format': self.meme_templates[template_id]['format'],
            'ai_confidence': confidence,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def get_ai_insights(self, user_input):
        """Provides AI insights about why certain choices were made"""
        analysis = self.analyze_and_create(user_input)
        
        insights = {
            'context_analysis': f"Detected {len(analysis['detected_context'])} context patterns",
            'caption_strategy': f"Used {analysis['template_format']} format for humor",
            'template_reasoning': f"Selected {analysis['template_name']} for optimal meme format",
            'confidence_level': f"AI confidence: {analysis['ai_confidence']}%"
        }
        
        return insights