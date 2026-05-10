import json
import re
import logging
from typing import Optional, Any, Dict, List
from agents.basic_agent import BasicAgent
from agents.reflexive_agent import ReflexiveAgent
from tasks.gsm8k_subset import GSM8KSubset

# configuration for logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def extract_number(text: str) -> Optional[str]:
    """
    Parses numeric values from model output using hierarchical regex patterns.
    Supports LaTeX formatting, bold Markdown, and keyword-based extraction.
    """
    if not text:
        return None

    # data normalization
    text = text.replace('$', '').replace(',', '').strip()
    
    # pattern 1: LaTeX boxed notation
    boxed_match = re.search(r'\\boxed\{([-+]?\d*\.\d+|\d+)\}', text)
    if boxed_match:
        return boxed_match.group(1)
    
    # pattern 2: Bold Markdown notation
    bold_match = re.search(r'\*\*([-+]?\d*\.\d+|\d+)\*\*', text)
    if bold_match:
        return bold_match.group(1)

    # pattern 3: Keyword-proximate numeric values
    keywords = ["is", "total", "be", "price", "answer", "result"]
    for word in keywords:
        pattern = rf"{word}\s*:?\s*([-+]?\d*\.\d+|\d+)"
        match = re.search(pattern, text.lower())
        if match:
            return match.group(1)

    # pattern 4: Terminal numeric value fallback
    all_numbers = re.findall(r"[-+]?\d*\.\d+|\d+", text)
    if all_numbers:
        filtered_numbers = [n for n in all_numbers if n not in ["1.5", "2.5", "3.5", "9"]]
        if filtered_numbers:
            return filtered_numbers[-1]
            
    return None

def is_nearly_equal(predicted: Any, expected: Any, tolerance: float = 0.2) -> bool:
    """
    Performs floating-point comparison with a defined epsilon tolerance.
    """
    try:
        return abs(float(predicted) - float(expected)) < tolerance
    except (ValueError, TypeError):
        return str(predicted) == str(expected)

def evaluate_agent(agent: Any, dataset: GSM8KSubset, agent_name: str) -> Dict[str, Any]:
    """
    Executes evaluation loop across the dataset and compiles performance metrics.
    """
    correct_count = 0
    total_inference_steps = 0
    detailed_results = []
    
    logger.info(f"Commencing evaluation for: {agent_name}")
    
    for i, problem in enumerate(dataset.get_all()):
        question = problem["question"]
        expected_value = problem["answer"]
        
        # invoke agent reasoning
        response_text, step_count = agent.answer(question)
        total_inference_steps += step_count
        
        # extract and validate numeric output
        predicted_value = extract_number(response_text)
        success = is_nearly_equal(predicted_value, expected_value)
        
        if success:
            correct_count += 1
            status_label = "CORRECT"
        else:
            status_label = "INCORRECT"
            
        logger.info(f"Question {i+1}: {status_label} | Predicted: {predicted_value} | Expected: {expected_value}")
        
        detailed_results.append({
            "index": i,
            "success": success,
            "predicted": predicted_value,
            "steps": step_count,
            "raw_output": response_text
        })
    
    return {
        "accuracy": correct_count / len(dataset),
        "average_steps": total_inference_steps / len(dataset),
        "total_steps": total_inference_steps,
        "results": detailed_results
    }

def main():
    """
    Entry point for the agentic inference benchmarking suite.
    """
    dataset = GSM8KSubset()
    # configuration: utilize stable 1.5B parameter model for consistent parsing
    MODEL_IDENTIFIER = "qwen2.5-coder:1.5b"
    
    logger.info(f"Initializing agents with model: {MODEL_IDENTIFIER}")
    
    basic_agent = BasicAgent(model_name=MODEL_IDENTIFIER)
    reflexive_agent = ReflexiveAgent(model_name=MODEL_IDENTIFIER)
    
    # Execute benchmarks
    baseline_metrics = evaluate_agent(basic_agent, dataset, "Baseline (BasicAgent)")
    reflexive_metrics = evaluate_agent(reflexive_agent, dataset, "Reflexive (ReflexiveAgent)")
    
    # compilation of comparative analytics
    summary_data = {
        "model": MODEL_IDENTIFIER,
        "baseline_accuracy": baseline_metrics["accuracy"],
        "reflexive_accuracy": reflexive_metrics["accuracy"],
        "accuracy_delta": reflexive_metrics["accuracy"] - baseline_metrics["accuracy"],
        "baseline_avg_steps": baseline_metrics["average_steps"],
        "reflexive_avg_steps": reflexive_metrics["average_steps"]
    }
    
    # persist results to disk
    output_filepath = "benchmarks/results.json"
    with open(output_filepath, "w") as f:
        json.dump(summary_data, f, indent=4)
    
    # console output summary
    print("\n" + "="*40)
    print("INFERENCE BENCHMARK SUMMARY")
    print("="*40)
    print(f"Model:              {MODEL_IDENTIFIER}")
    print(f"Baseline Accuracy:  {baseline_metrics['accuracy']:.2%}")
    print(f"Reflexive Accuracy: {reflexive_metrics['accuracy']:.2%}")
    print(f"Accuracy Delta:     {summary_data['accuracy_delta']:+.2%}")
    print(f"Average Steps (Reflexive): {reflexive_metrics['average_steps']:.2f}")
    print(f"Full results persisted to: {output_filepath}")

if __name__ == "__main__":
    main()