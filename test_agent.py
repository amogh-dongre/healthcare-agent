import sys
sys.path.append('..')
from agent import HealthcareAgent

def test_symptom_detection():
    agent = HealthcareAgent()
    symptoms = agent.extract_symptoms("I have a fever and headache")
    assert 'fever' in symptoms
    assert 'headache' in symptoms
    print("✓ Symptom detection test passed")

def test_intent_detection():
    agent = HealthcareAgent()
    intent = agent.detect_intent("I need to book an appointment")
    assert intent == 'appointment'
    print("✓ Intent detection test passed")

def test_symptom_check():
    agent = HealthcareAgent()
    response = agent.check_symptoms(['fever'])
    assert 'fever' in response.lower()
    print("✓ Symptom check test passed")

if __name__ == "__main__":
    print("Running tests...\n")
    test_symptom_detection()
    test_intent_detection()
    test_symptom_check()
    print("\n✅ All tests passed!")
