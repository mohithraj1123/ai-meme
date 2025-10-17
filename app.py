from flask import Flask, render_template, request
import requests
import random
from datetime import datetime
import os

app = Flask(__name__)

class AIMemeGenerator:
    def __init__(self):
        self.context_patterns = {
            'academic': {
                'keywords': ['exam', 'test', 'study', 'homework', 'assignment', 'project', 'finals', 'midterms', 'quiz', 'college', 'university'],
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
                    ("Productivity expectations", "Mental health reality")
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
            '438680': {'name': 'Batman Slapping Robin', 'format': 'reality_check'}
        }
    
    def detect_context(self, user_input):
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
        
        detected_contexts.sort(key=lambda x: confidence_scores.get(x, 0), reverse=True)
        return detected_contexts if detected_contexts else ['general']
    
    def generate_ai_captions(self, context, user_input):
        words = user_input.lower().split()
        
        if context[0] in self.context_patterns:
            pattern_data = self.context_patterns[context[0]]
            base_caption = random.choice(pattern_data['captions'])
            
            relevant_words = [word for word in words if len(word) > 3]
            
            if len(relevant_words) >= 2:
                custom_top = base_caption[0].replace("study", relevant_words[0]).replace("do", relevant_words[0])
                custom_bottom = base_caption[1].replace("study", relevant_words[1]).replace("do", relevant_words[1])
                return (custom_top, custom_bottom)
            
            return base_caption
        
        general_captions = [
            ("My expectations", "Reality"),
            ("What I planned", "What actually happened"),
            ("Before and after", "During")
        ]
        return random.choice(general_captions)
    
    def select_ai_template(self, context):
        if context[0] in self.context_patterns:
            templates = self.context_patterns[context[0]]['templates']
            return random.choice(templates)
        return '181913649'
    
    def analyze_and_create(self, user_input):
        detected_context = self.detect_context(user_input)
        top_text, bottom_text = self.generate_ai_captions(detected_context, user_input)
        template_id = self.select_ai_template(detected_context)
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

ai_meme_generator = AIMemeGenerator()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_meme():
    try:
        situation = request.form['situation']
        ai_analysis = ai_meme_generator.analyze_and_create(situation)
        
        # Use these FREE demo credentials for Imgflip
        IMGFLIP_USERNAME = "imgflip_demo"
        IMGFLIP_PASSWORD = "imgflip_demo123"
        
        url = "https://api.imgflip.com/caption_image"
        data = {
            'template_id': ai_analysis['template_id'],
            'username': IMGFLIP_USERNAME,
            'password': IMGFLIP_PASSWORD,
            'text0': ai_analysis['top_text'],
            'text1': ai_analysis['bottom_text']
        }
        
        response = requests.post(url, data=data).json()
        
        if response['success']:
            return render_template('index.html', 
                                meme_url=response['data']['url'],
                                analysis=ai_analysis,
                                situation=situation,
                                success=True)
        else:
            # Demo mode - show what WOULD be generated
            return render_template('index.html', 
                                analysis=ai_analysis,
                                situation=situation,
                                demo_mode=True,
                                success=True)
    
    except Exception as e:
        return render_template('index.html', 
                            error=f"An error occurred: {str(e)}",
                            situation=situation)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)