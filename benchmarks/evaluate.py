import json
import re
from agents.basic_agent import BasicAgent
from agents.reflexive_agent import ReflexiveAgent
from tasks.gsm8k_subset import GSM8KSubset


def extract_number(text):
    """Extract the first number from text.
    
    Args:
        text: Input text string
        
    Returns:
        Extracted number as string, or None if no number found
    """
    # Look for numbers in the text
    numbers = re.findall(r'\d+', text)
    if numbers:
        return numbers[-1]  # Return the last number (often the final answer)
    return None


def evaluate_agent(agent, dataset):
    """Evaluate an agent on a dataset.
    
    Args:
        agent: Agent instance
        dataset: Dataset instance
        
    Returns:
        Dictionary with accuracy, total_steps, and per-question results
    """
    correct = 0
    total_steps = 0
    results = []
    
    for i, problem in enumerate(dataset.get_all()):
        question = problem["question"]
        expected_answer = problem["answer"]
        
        # Get answer and step count
        answer, num_steps = agent.answer(question)
        total_steps += num_steps
        
        # Extract number from answer
        predicted_number = extract_number(answer)
        is_correct = (predicted_number == expected_answer)
        
        if is_correct:
            correct += 1
        
        results.append({
            "question_idx": i,
            "question": question,
            "expected_answer": expected_answer,
            "predicted_answer": answer,
            "predicted_number": predicted_number,
            "correct": is_correct,
            "inference_steps": num_steps
        })
    
    accuracy = correct / len(dataset)
    
    return {
        "accuracy": accuracy,
        "total_inference_steps": total_steps,
        "average_steps_per_question": total_steps / len(dataset),
        "results": results
    }


def main():
    """Run evaluation comparing basic and reflexive agents."""
    print("Loading dataset...")
    dataset = GSM8KSubset()
    
    print("Initializing agents...")
    basic_agent = BasicAgent()
    reflexive_agent = ReflexiveAgent()
    
    print("Evaluating basic agent...")
    basic_results = evaluate_agent(basic_agent, dataset)
    
    print("Evaluating reflexive agent...")
    reflexive_results = evaluate_agent(reflexive_agent, dataset)
    
    # Calculate improvement
    accuracy_improvement = reflexive_results["accuracy"] - basic_results["accuracy"]
    relative_improvement = (accuracy_improvement / basic_results["accuracy"] * 100) if basic_results["accuracy"] > 0 else 0
    
    # Compile final results
    final_results = {
        "basic_agent": {
            "accuracy": basic_results["accuracy"],
            "total_inference_steps": basic_results["total_inference_steps"],
            "average_steps_per_question": basic_results["average_steps_per_question"]
        },
        "reflexive_agent": {
            "accuracy": reflexive_results["accuracy"],
            "total_inference_steps": reflexive_results["total_inference_steps"],
            "average_steps_per_question": reflexive_results["average_steps_per_question"]
        },
        "improvement": {
            "accuracy_improvement": accuracy_improvement,
            "relative_improvement_percent": relative_improvement,
            "steps_increase": reflexive_results["total_inference_steps"] - basic_results["total_inference_steps"]
        },
        "detailed_results": {
            "basic_agent": basic_results["results"],
            "reflexive_agent": reflexive_results["results"]
        }
    }
    
    # Save results
    output_path = "benchmarks/results.json"
    with open(output_path, "w") as f:
        json.dump(final_results, f, indent=2)
    
    print(f"\nResults saved to {output_path}")
    print(f"\nBasic Agent Accuracy: {basic_results['accuracy']:.2%}")
    print(f"Reflexive Agent Accuracy: {reflexive_results['accuracy']:.2%}")
    print(f"Improvement: {accuracy_improvement:+.2%} ({relative_improvement:+.1f}%)")
    print(f"\nBasic Agent Avg Steps: {basic_results['average_steps_per_question']:.2f}")
    print(f"Reflexive Agent Avg Steps: {reflexive_results['average_steps_per_question']:.2f}")


if __name__ == "__main__":
    main()

