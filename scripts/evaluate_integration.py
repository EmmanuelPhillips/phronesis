
import json
import csv
from pathlib import Path

from phronesis.database import initialize_database
from phronesis.models import Skill
from phronesis.repository import (
    create_learner,
    create_mastery,
    create_skill,
    create_tasks,
    get_all_tasks,
)
from phronesis.task_generation import parse_generated_tasks
from phronesis.task_selector import select_next_task
from phronesis.task_verification import verify_task


DATABASE_PATH = Path("evaluation/integration_test.db")
RESULTS_PATH = Path("evaluation/integration_results.csv")

VALID_SKILL_IDS = {"loops", "conditionals"}

GENERATED_RESPONSE = {
    "tasks": [
        {
            "title": "Counting to three",
            "description": "Trace a loop that prints three numbers.",
            "code": "for i in range(1, 4):\n    print(i)",
            "task_type": "predict_output",
            "difficulty": 1,
            "expected_answer": "1\n2\n3",
            "skill_ids": ["loops"],
            "hints": [
                "Look at the starting and stopping values of range().",
                "Remember that the stopping value is excluded.",
            ],
        },
        {
            "title": "Even numbers",
            "description": "Trace a loop that prints even numbers.",
            "code": "for i in range(2, 7, 2):\n    print(i)",
            "task_type": "predict_output",
            "difficulty": 2,
            "expected_answer": "2\n4\n6",
            "skill_ids": ["loops"],
            "hints": [
                "Look at the third argument of range().",
                "The loop increases i by two each iteration.",
            ],
        },
        {
            "title": "Conditional output",
            "description": "Trace a conditional inside a loop.",
            "code": (
                "for i in range(1, 4):\n"
                "    if i > 1:\n"
                "        print(i)"
            ),
            "task_type": "predict_output",
            "difficulty": 2,
            "expected_answer": "2\n3",
            "skill_ids": ["conditionals", "loops"],
            "hints": [
                "Evaluate the condition during each iteration.",
                "Only values greater than one are printed.",
            ],
        },
    ]
}


def run_experiment():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    if DATABASE_PATH.exists():
        DATABASE_PATH.unlink()

    initialize_database(DATABASE_PATH)

    results = []

    def record(stage, passed, details):
        results.append({
            "stage": stage,
            "passed": passed,
            "details": details,
        })

    # Stage 1: Parse and structurally validate generated exercises.
    tasks = parse_generated_tasks(
        json.dumps(GENERATED_RESPONSE),
        VALID_SKILL_IDS,
        expected_difficulty=None,
    )

    record(
        "generation_and_structural_validation",
        len(tasks) == 3,
        f"Parsed {len(tasks)} exercises.",
    )

    # Stage 2: Verify Python code and expected output.
    verification_results = [
        verify_task(task)
        for task in tasks
    ]

    verified_tasks = [
        task
        for task, result in zip(tasks, verification_results)
        if result.is_valid
    ]

    record(
        "execution_verification",
        len(verified_tasks) == len(tasks),
        f"{len(verified_tasks)}/{len(tasks)} exercises verified.",
    )

    # Stage 3: Create the skills required by the tasks.
    create_skill(
        Skill(
            id="loops",
            name="Loops",
            description="Understanding iteration in Python.",
        ),
        DATABASE_PATH,
    )

    create_skill(
        Skill(
            id="conditionals",
            name="Conditionals",
            description="Understanding conditional statements.",
        ),
        DATABASE_PATH,
    )

    # Stage 4: Store verified exercises.
    create_tasks(verified_tasks, DATABASE_PATH)

    stored_tasks = get_all_tasks(DATABASE_PATH)

    record(
        "database_storage_and_retrieval",
        len(stored_tasks) == len(verified_tasks),
        f"Stored and retrieved {len(stored_tasks)} exercises.",
    )

    # Stage 5: Create a learner with different mastery levels.
    learner = create_learner(
        "Integration Test Learner",
        DATABASE_PATH,
    )

    create_mastery(
        learner.id,
        "loops",
        0.20,
        DATABASE_PATH,
    )

    create_mastery(
        learner.id,
        "conditionals",
        0.80,
        DATABASE_PATH,
    )

    # Stage 6: Check adaptive task selection.
    selected_task = select_next_task(
        learner.id,
        DATABASE_PATH,
    )

    selection_passed = (
        selected_task is not None
        and "loops" in selected_task.skill_ids
        and selected_task.difficulty == 1
    )

    record(
        "adaptive_task_selection",
        selection_passed,
        (
            f"Selected: {selected_task.title}"
            if selected_task else "No task selected."
        ),
    )

    return results


def save_results(results):
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_PATH.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["stage", "passed", "details"],
        )

        writer.writeheader()
        writer.writerows(results)


def main():
    results = run_experiment()
    save_results(results)

    passed = sum(result["passed"] for result in results)

    print("\nEnd-to-end integration results")
    print("-" * 40)

    for result in results:
        status = "PASS" if result["passed"] else "FAIL"

        print(f"{status}: {result['stage']}")
        print(f"  {result['details']}")

    print("-" * 40)
    print(f"Passed: {passed}/{len(results)}")
    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    main()

