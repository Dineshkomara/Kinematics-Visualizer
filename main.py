import json
import os
import time

# ==============================================================================
# Phase 1: The Core Logic - Backend Brain
# This script simulates the backend logic for our Kinematics Visualizer.
# It includes a mock LLM function to generate a structured response for a
# kinematics problem and a parsing function to extract key data for animation.
# ==============================================================================

# --- Setup Instructions ---
# 1. Ensure you have Python 3.12 installed.
# 2. Create a new directory for your project, e.g., `kinematics-project`.
# 3. Navigate to the directory in your terminal.
# 4. Create a virtual environment to manage dependencies:
#    python -m venv venv
# 5. Activate the virtual environment:
#    On macOS/Linux: source venv/bin/activate
#    On Windows: venv\Scripts\activate
# 6. Install the required libraries using the provided `requirements.txt`.
#    pip install -r requirements.txt
#
# --- requirements.txt ---
# You can create a file named `requirements.txt` with the following content:
# requests
#
# Note: For this initial script, `requests` is a placeholder for future API calls.

# ==============================================================================
# Part 1: Mock LLM and Data Parsing
# This section contains a mock LLM response function and the parser.
# In a later phase, this will be replaced by a real API call.
# ==============================================================================

def get_llm_response(question):
    """
    MOCK function to simulate an LLM's response to a kinematics question.
    
    In a real scenario, this function would make an API call to a model
    like Gemini 2.5 Flash, which would process the question and
    generate the structured output. For now, we use a static,
    pre-defined response that we can easily parse.

    Args:
        question (str): The user's input physics problem.

    Returns:
        str: A JSON-like string with the solution and parameters.
    """
    print(f"Simulating LLM response for question: '{question}'...")
    time.sleep(2)  # Simulate API latency

    # This is an example of the desired output format from the LLM.
    # We will engineer a prompt later that forces the LLM to provide
    # this specific JSON-like structure.
    # The JSON string includes the problem type, solution steps, and parameters.
    # We'll use a 2D projectile motion example for our first pass.
    
    response = """
{
    "problem_type": "Projectile Motion",
    "solution_steps": [
        "Identify knowns: Initial velocity ($v_i$) = 20 m/s, launch angle ($θ$) = 30°, acceleration due to gravity ($g$) = 9.8 m/s².",
        "Decompose initial velocity into horizontal ($v_{ix}$) and vertical ($v_{iy}$) components.",
        "Calculate the time to reach the maximum height using the vertical motion equation: $t = v_{iy}/g$.",
        "Calculate the maximum height reached using the vertical motion equation: $h = v_{iy}t - 0.5gt^2$.",
        "Calculate the total time of flight (2 * time to max height).",
        "Calculate the total horizontal distance (range) using the horizontal motion equation: $R = v_{ix}T$.",
        "Summarize the final results."
    ],
    "parameters_for_animation": {
        "initial_velocity": 20,
        "angle_in_degrees": 30,
        "gravity": 9.8,
        "initial_position": [0, 0]
    }
}
    """
    return response

def parse_llm_output(llm_output):
    """
    Parses the JSON-like output from the LLM into a Python dictionary.

    Args:
        llm_output (str): The raw string output from the LLM.

    Returns:
        dict: A dictionary containing the structured problem data.
    """
    try:
        # We need to clean up the string to ensure it's valid JSON
        # For our mock, we'll assume it's already clean.
        data = json.loads(llm_output)
        return data
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON: {e}")
        return None

# ==============================================================================
# Main execution for testing
# This block runs the functions to demonstrate their behavior.
# ==============================================================================

if __name__ == "__main__":
    # Example question we will eventually receive from the user interface
    question = "A ball is launched from the ground with an initial velocity of 20 m/s at an angle of 30 degrees. How far does it travel horizontally?"

    # Step 1: Get the mock LLM response
    llm_raw_output = get_llm_response(question)

    # Step 2: Parse the LLM's output
    structured_data = parse_llm_output(llm_raw_output)

    if structured_data:
        print("\n--- LLM Response Parsed Successfully! ---")
        print("Problem Type:", structured_data.get("problem_type"))
        print("\nSolution Steps:")
        for step in structured_data.get("solution_steps"):
            print(f"- {step}")
        
        print("\nAnimation Parameters:")
        for key, value in structured_data.get("parameters_for_animation").items():
            print(f"  - {key}: {value}")
            
        print("\nThis structured data is exactly what we will use to drive the Manim animation in the next phase.")
    else:
        print("\nFailed to parse LLM response. Please check the mock output format.")