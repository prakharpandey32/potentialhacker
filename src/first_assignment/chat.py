#!/usr/bin/env python
from dotenv import load_dotenv
load_dotenv()

import sys
from datetime import datetime
from crew import FirstAssignment

def chat_with_advisor():
    print("Ask your Digital Twin advisor a question about law, history, politics, or economics:")
    print("Type 'quit' to exit")
    
    while True:
        question = input("\nYour question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            break
            
        if not question:
            continue
            
        inputs = {
            'topic': question,
            'current_year': str(datetime.now().year)
        }
        
        try:
            result = FirstAssignment().crew().kickoff(inputs=inputs)
            print(f"\nAdvisor: {result}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    chat_with_advisor()