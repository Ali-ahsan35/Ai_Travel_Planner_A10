#!/usr/bin/env python
import sys
import logging
from datetime import datetime
from dotenv import load_dotenv
from ai_travel_planner.crew import AiTravelPlanner
import warnings
warnings.filterwarnings("ignore")
import logging
logging.getLogger("litellm").setLevel(logging.ERROR)

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)


# GET USER INPUT
def get_user_input():
    print("\n" + "="*50)
    print("   Welcome to AI Travel Planner 🌍")
    print("="*50 + "\n")

    destination = input("Enter your destination: ").strip()
    while not destination:
        print("Destination cannot be empty!")
        destination = input("Enter your destination: ").strip()

    travel_dates = input("Enter travel dates (e.g. Jan 10 to Jan 15 2025): ").strip()
    while not travel_dates:
        print("Travel dates cannot be empty!")
        travel_dates = input("Enter travel dates: ").strip()

    budget = input("Enter your total budget (e.g. $1000): ").strip()
    while not budget:
        print("Budget cannot be empty!")
        budget = input("Enter your total budget: ").strip()

    preferences = input("Enter your preferences (optional, press Enter to skip): ").strip()
    if not preferences:
        preferences = "No specific preferences provided"

    return {
        "destination": destination,
        "travel_dates": travel_dates,
        "budget": budget,
        "preferences": preferences
    }


# DISPLAY INPUTS
def display_inputs(inputs):
    print("\n" + "="*50)
    print("   Your Travel Details")
    print("="*50)
    print(f"  Destination  : {inputs['destination']}")
    print(f"  Travel Dates : {inputs['travel_dates']}")
    print(f"  Budget       : {inputs['budget']}")
    print(f"  Preferences  : {inputs['preferences']}")
    print("="*50 + "\n")


# RUN THE CREW
def run():
    try:
        # Get input from user
        inputs = get_user_input()

        # Show what user entered
        display_inputs(inputs)

        print("Starting AI Travel Planner... This may take a few minutes.\n")
        logger.info(f"Starting travel planning for: {inputs['destination']}")

        # Record start time
        start_time = datetime.now()

        with open('output/travel_plan.md', 'w') as f:
            f.write('')

        # Run the crew with user inputs
        result = AiTravelPlanner().crew().kickoff(inputs=inputs)

        # Record end time
        end_time = datetime.now()
        duration = (end_time - start_time).seconds

        print("\n" + "="*50)
        print("   Travel Plan Generated Successfully!")
        print("="*50)
        print(f"\n{result}\n")
        print(f"Time taken: {duration} seconds")
        print("Full plan saved to: output/travel_plan.md")
        print("Execution log saved to: output/execution.log")
        logger.info(f"Travel planning completed in {duration} seconds")

    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
        sys.exit(0)

    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        print(f"\nError: {str(e)}")
        print("Please check output/execution.log for details.")
        sys.exit(1)


# ENTRY POINT
if __name__ == "__main__":
    run()
