import json
import re
from datetime import datetime

class HealthcareAgent:
    def _init_(self):
        self.patient_data = {}
        self.conversation_history = []
        
        # Medical knowledge base
        self.symptoms_db = {
            'fever': {
                'severity': 'moderate',
                'suggestions': ['Rest', 'Drink fluids', 'Take paracetamol', 'Monitor temperature'],
                'warning': 'If fever > 103°F or lasts > 3 days, consult doctor'
            },
            'headache': {
                'severity': 'mild',
                'suggestions': ['Rest in quiet room', 'Stay hydrated', 'Take pain reliever'],
                'warning': 'If severe or with vision problems, seek immediate care'
            },
            'cough': {
                'severity': 'mild',
                'suggestions': ['Stay hydrated', 'Use honey', 'Avoid irritants'],
                'warning': 'If persistent > 2 weeks or bloody, see doctor'
            },
            'chest pain': {
                'severity': 'severe',
                'suggestions': ['SEEK IMMEDIATE MEDICAL ATTENTION'],
                'warning': 'This could be serious. Call emergency services'
            }
        }
        
    def greet(self):
        print("\n" + "="*60)
        print("         HEALTHCARE AGENT - LAB EXPERIMENT")
        print("="*60)
        print("\nHello! I'm your healthcare assistant.")
        print("I can help you with:")
        print("  1. Symptom checking")
        print("  2. Basic health advice")
        print("  3. Medication reminders")
        print("  4. Health tracking")
        print("\nType 'exit' or 'quit' to end the session.")
        print("="*60 + "\n")
    
    def extract_symptoms(self, text):
        """Extract symptoms from user input"""
        text_lower = text.lower()
        found_symptoms = []
        
        for symptom in self.symptoms_db.keys():
            if symptom in text_lower:
                found_symptoms.append(symptom)
        
        return found_symptoms
    
    def check_symptoms(self, symptoms):
        """Analyze symptoms and provide advice"""
        if not symptoms:
            return "I couldn't identify specific symptoms. Could you describe what you're feeling?"
        
        response = "\n📋 SYMPTOM ANALYSIS:\n" + "-"*50 + "\n"
        
        for symptom in symptoms:
            info = self.symptoms_db[symptom]
            response += f"\n🔹 {symptom.upper()}\n"
            response += f"   Severity: {info['severity']}\n"
            response += f"   Suggestions:\n"
            for suggestion in info['suggestions']:
                response += f"     • {suggestion}\n"
            response += f"   ⚠  {info['warning']}\n"
        
        return response
    
    def detect_intent(self, user_input):
        """Simple intent detection"""
        user_input = user_input.lower()
        
        if any(word in user_input for word in ['symptom', 'feel', 'pain', 'sick', 'hurt', 'ache']):
            return 'symptom_check'
        elif any(word in user_input for word in ['appointment', 'schedule', 'book']):
            return 'appointment'
        elif any(word in user_input for word in ['medicine', 'medication', 'drug', 'prescription']):
            return 'medication'
        elif any(word in user_input for word in ['advice', 'tip', 'help', 'suggest']):
            return 'advice'
        else:
            return 'general'
    
    def handle_appointment(self):
        """Handle appointment booking"""
        response = "\n📅 APPOINTMENT BOOKING:\n" + "-"*50 + "\n"
        response += "I can help you schedule an appointment.\n"
        response += "Available specialties:\n"
        response += "  • General Practitioner\n"
        response += "  • Cardiologist\n"
        response += "  • Dermatologist\n"
        response += "  • Dentist\n"
        response += "\nNote: This is a simulation for lab experiment."
        return response
    
    def handle_medication(self):
        """Handle medication queries"""
        response = "\n💊 MEDICATION INFORMATION:\n" + "-"*50 + "\n"
        response += "Common medications:\n"
        response += "  • Paracetamol: For fever and pain (500mg every 6 hours)\n"
        response += "  • Ibuprofen: For inflammation (200-400mg every 6-8 hours)\n"
        response += "  • Cetirizine: For allergies (10mg once daily)\n"
        response += "\n⚠  Always consult a doctor before taking medications."
        return response
    
    def handle_advice(self):
        """Provide general health advice"""
        response = "\n💡 GENERAL HEALTH TIPS:\n" + "-"*50 + "\n"
        response += "  • Drink 8 glasses of water daily\n"
        response += "  • Get 7-8 hours of sleep\n"
        response += "  • Exercise 30 minutes daily\n"
        response += "  • Eat balanced diet with fruits and vegetables\n"
        response += "  • Regular health checkups\n"
        response += "  • Manage stress through meditation\n"
        return response
    
    def process_input(self, user_input):
        """Main processing function"""
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user': user_input
        })
        
        intent = self.detect_intent(user_input)
        
        if intent == 'symptom_check':
            symptoms = self.extract_symptoms(user_input)
            response = self.check_symptoms(symptoms)
        elif intent == 'appointment':
            response = self.handle_appointment()
        elif intent == 'medication':
            response = self.handle_medication()
        elif intent == 'advice':
            response = self.handle_advice()
        else:
            response = "\nI'm here to help! You can ask me about:\n"
            response += "  • Your symptoms (e.g., 'I have a fever and headache')\n"
            response += "  • Booking appointments\n"
            response += "  • Medication information\n"
            response += "  • General health advice\n"
        
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'agent': response
        })
        
        return response
    
    def save_session(self):
        """Save conversation history"""
        filename = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
        print(f"\n💾 Session saved to {filename}")
    
    def run(self):
        """Main loop"""
        self.greet()
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    print("\n👋 Thank you for using Healthcare Agent!")
                    print("Take care and stay healthy!")
                    
                    save = input("\nSave session? (y/n): ").lower()
                    if save == 'y':
                        self.save_session()
                    break
                
                response = self.process_input(user_input)
                print(f"\nAgent: {response}\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Session interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                print("Please try again.")

if __name__ == "_main_":
    agent = HealthcareAgent()
    agent.run()
