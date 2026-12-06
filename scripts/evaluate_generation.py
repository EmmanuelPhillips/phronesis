import csv
import statistics
import time
from pathlib import Path

from ollama import Client

from phronesis.llm_generator import OllamaTaskGenerator


# Experimental configuration
MODEL = "qwen2.5-coder:7b"
TOPIC = "Python loops"
SKILL_IDS = ["loops"]
VALID_SKILL_IDS = {"code-tracing", "conditionals", "loops"}
DIFFICULTY = 3

EXERCISES_PER_RUN = 5
NUMBER_OF_RUNS = 5
MAX_ATTEMPTS = 3

RESULTS_DIR = Path("evaluation")
RESULTS_FILE = RESULTS_DIR / "generation_results.csv"

class RecordingClient:
    def __init__(self, client=None):
        self.client = client or Client()
        self.calls = []

    def chat(self, **kwargs):
        start_time = time.perf_counter()

        response = self.client.chat(**kwargs)

        elapsed_time = time.perf_counter() - start_time

        self.calls.append({
            "duration_seconds": elapsed_time,
            "response_text": response.message.content or "",
        })

        return response

def run_generation():
    recording_client = RecordingClient()

    generator = OllamaTaskGenerator(
        client=recording_client,
        model=MODEL,
    )

    start_time = time.perf_counter()

    try:
        tasks = generator.generate_tasks(
            topic=TOPIC,
            skill_ids=SKILL_IDS,
            valid_skill_ids=VALID_SKILL_IDS,
            difficulty=DIFFICULTY,
            count=EXERCISES_PER_RUN,
            max_attempts=MAX_ATTEMPTS,
        )

        successful = True
        error = ""

    except Exception as exception:
        tasks = []
        successful = False
        error = str(exception)

    elapsed_time = time.perf_counter() - start_time

    return {
        "successful": successful,
        "tasks_returned": len(tasks),
        "ollama_calls": len(recording_client.calls),
        "generation_time_seconds": elapsed_time,
        "error": error,
    }

def run_experiment():
    RESULTS_DIR.mkdir(exist_ok=True)

    results = []

    for run_number in range(1, NUMBER_OF_RUNS + 1):
        print(f"\nStarting run {run_number}/{NUMBER_OF_RUNS}...")

        result = run_generation()
        result["run_number"] = run_number

        results.append(result)

        print(f"Successful: {result['successful']}")
        print(f"Tasks returned: {result['tasks_returned']}")
        print(f"Ollama calls: {result['ollama_calls']}")
        print(
            f"Generation time: "
            f"{result['generation_time_seconds']:.2f} seconds"
        )

        if result["error"]:
            print(f"Error: {result['error']}")

    return results

def save_results(results):
    if not results:
        print("No results to save.")
        return

    with RESULTS_FILE.open("w", newline="") as csv_file:
        fieldnames = results[0].keys()

        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {RESULTS_FILE}")

def analyse_results(results):
    successful_runs = [
        result for result in results
        if result["successful"]
    ]

    if not successful_runs:
        print("No successful runs to analyse.")
        return

    times = [
        result["generation_time_seconds"]
        for result in successful_runs
    ]

    print("\n--- Generation Evaluation Summary ---")
    print(f"Successful runs: {len(successful_runs)}/{len(results)}")
    print(f"Average time: {statistics.mean(times):.2f} seconds")
    print(f"Median time: {statistics.median(times):.2f} seconds")
    print(
        f"Standard deviation: "
        f"{statistics.pstdev(times):.2f} seconds"
    )

if __name__ == "__main__":
    experiment_results = run_experiment()
    save_results(experiment_results)
    analyse_results(experiment_results)
