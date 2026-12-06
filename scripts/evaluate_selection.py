from pathlib import Path
import csv

from phronesis.database import initialize_database
from phronesis.models import Attempt, Skill, Task
from phronesis.repository import (
    create_learner,
    create_mastery,
    create_skill,
    create_tasks,
    record_attempt,
)
from phronesis.task_selector import select_next_task


# Experimental configuration
DB_PATH = Path("evaluation/selection_test.db")

LEARNER_ID = "evaluation-learner"


def setup_database():
    """Create a clean database with evaluation skills and learner."""

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    if DB_PATH.exists():
        DB_PATH.unlink()

    initialize_database(DB_PATH)

    skills = [
        Skill(
            id="loops",
            name="Loops",
            description="Understanding iteration and loops.",
        ),
        Skill(
            id="conditionals",
            name="Conditionals",
            description="Understanding conditional statements.",
        ),
        Skill(
            id="variables",
            name="Variables",
            description="Understanding variables and assignment.",
        ),
    ]

    for skill in skills:
        create_skill(skill, DB_PATH)

    create_learner(
        name="Evaluation Learner",
        db_path=DB_PATH,
        learner_id=LEARNER_ID,
    )


def create_evaluation_tasks():
    """Create a fixed set of exercises for testing task selection."""

    tasks = [
        Task(
            id="loops-a",
            title="Basic loop",
            description="Predict the output of this loop.",
            code="for i in range(2):\n    print(i)",
            task_type="predict_output",
            difficulty=1,
            expected_answer="0\n1",
            skill_ids=["loops"],
            hints=["Consider the values produced by range(2)."],
        ),
        Task(
            id="loops-b",
            title="Loop with a different range",
            description="Predict the output of this loop.",
            code="for i in range(1, 4):\n    print(i)",
            task_type="predict_output",
            difficulty=1,
            expected_answer="1\n2\n3",
            skill_ids=["loops"],
            hints=["Look at the start and stop values of range."],
        ),
        Task(
            id="loops-c",
            title="Loop with an accumulator",
            description="Predict the output of this loop.",
            code="total = 0\nfor i in range(3):\n    total += i\nprint(total)",
            task_type="predict_output",
            difficulty=3,
            expected_answer="3",
            skill_ids=["loops"],
            hints=["Track how total changes on each iteration."],
        ),
        Task(
            id="conditionals-a",
            title="Basic conditional",
            description="Predict the output of this conditional.",
            code="x = 5\nif x > 3:\n    print('yes')",
            task_type="predict_output",
            difficulty=1,
            expected_answer="yes",
            skill_ids=["conditionals"],
            hints=["Evaluate the condition first."],
        ),
        Task(
            id="conditionals-b",
            title="Conditional with an else branch",
            description="Predict the output of this conditional.",
            code="x = 2\nif x > 3:\n    print('yes')\nelse:\n    print('no')",
            task_type="predict_output",
            difficulty=2,
            expected_answer="no",
            skill_ids=["conditionals"],
            hints=["Consider which branch executes when the condition is false."],
        ),
        Task(
            id="variables-a",
            title="Variable assignment",
            description="Predict the output of this code.",
            code="x = 4\nx = x + 3\nprint(x)",
            task_type="predict_output",
            difficulty=1,
            expected_answer="7",
            skill_ids=["variables"],
            hints=["Follow the value assigned to x."],
        ),
        Task(
            id="variables-b",
            title="Multiple variable assignments",
            description="Predict the output of this code.",
            code="x = 5\ny = x * 2\nx = 3\nprint(y)",
            task_type="predict_output",
            difficulty=2,
            expected_answer="10",
            skill_ids=["variables"],
            hints=["Remember that y keeps the value calculated when it was assigned."],
        ),
    ]

    create_tasks(tasks, DB_PATH)

def create_evaluation_learner(
    learner_id: str,
    mastery_levels: dict[str, float] | None = None,
):
    """Create a learner and optionally assign initial mastery levels."""

    create_learner(
        name=f"Evaluation Learner {learner_id}",
        db_path=DB_PATH,
        learner_id=learner_id,
    )

    if mastery_levels:
        for skill_id, probability in mastery_levels.items():
            create_mastery(
                learner_id,
                skill_id,
                probability,
                DB_PATH,
            )

def record_evaluation_attempt(
    learner_id: str,
    task_id: str,
):
    """Record a previous attempt for an evaluation learner."""

    attempt = Attempt(
        id=f"{learner_id}-{task_id}",
        learner_id=learner_id,
        task_id=task_id,
        submitted_answer="evaluation answer",
        is_correct=True,
        hints_used=0,
        duration_seconds=10,
    )

    record_attempt(attempt, DB_PATH)


def run_scenarios():
    """Run controlled scenarios to evaluate adaptive task selection."""

    results = []

    # Scenario 1: Prioritise the learner's weakest skill.
    learner_id = "scenario-1"
    create_evaluation_learner(
        learner_id,
        {
            "loops": 0.20,
            "conditionals": 0.80,
            "variables": 0.60,
        },
    )

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Weakest skill prioritisation",
        "expected": "loops-a",
        "actual": selected.id if selected else None,
    })

    # Scenario 2: Prefer an uncompleted task within the weakest skill.
    learner_id = "scenario-2"
    create_evaluation_learner(
        learner_id,
        {
            "loops": 0.10,
            "conditionals": 0.80,
            "variables": 0.60,
        },
    )

    record_evaluation_attempt(learner_id, "loops-a")

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Uncompleted task prioritisation",
        "expected": "loops-b",
        "actual": selected.id if selected else None,
    })

    # Scenario 3: Fall back to another skill when the weakest is exhausted.
    learner_id = "scenario-3"
    create_evaluation_learner(
        learner_id,
        {
            "loops": 0.10,
            "conditionals": 0.80,
            "variables": 0.60,
        },
    )

    for task_id in ["loops-a", "loops-b", "loops-c"]:
        record_evaluation_attempt(learner_id, task_id)

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Fallback when weakest skill is exhausted",
        "expected": "conditionals-a",
        "actual": selected.id if selected else None,
    })

    # Scenario 4: Repeat a task when all available tasks have been attempted.
    learner_id = "scenario-4"
    create_evaluation_learner(
        learner_id,
        {
            "loops": 0.10,
            "conditionals": 0.80,
            "variables": 0.60,
        },
    )

    all_task_ids = [
        "loops-a",
        "loops-b",
        "loops-c",
        "conditionals-a",
        "conditionals-b",
        "variables-a",
        "variables-b",
    ]

    for task_id in all_task_ids:
        record_evaluation_attempt(learner_id, task_id)

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Repetition when all tasks are attempted",
        "expected": "loops-a",
        "actual": selected.id if selected else None,
    })

    # Scenario 5: Resolve equal mastery using alphabetical skill ID.
    learner_id = "scenario-5"
    create_evaluation_learner(
        learner_id,
        {
            "loops": 0.40,
            "conditionals": 0.40,
            "variables": 0.90,
        },
    )

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Equal mastery tie-breaking",
        "expected": "conditionals-a",
        "actual": selected.id if selected else None,
    })

    # Scenario 6: Use default mastery when no records exist.
    learner_id = "scenario-6"
    create_evaluation_learner(learner_id)

    selected = select_next_task(learner_id, DB_PATH)

    results.append({
        "scenario": "Default mastery without records",
        "expected": "conditionals-a",
        "actual": selected.id if selected else None,
    })

    return results

def analyse_results(results):
    """Calculate the overall task selection success rate."""

    total = len(results)

    passed = sum(
        result["expected"] == result["actual"]
        for result in results
    )

    success_rate = (passed / total) * 100 if total else 0

    print("\nAdaptive Task Selection Results")
    print("--------------------------------")

    for result in results:
        passed_scenario = result["expected"] == result["actual"]

        status = "PASS" if passed_scenario else "FAIL"

        print(
            f"{result['scenario']}: {status} "
            f"(expected: {result['expected']}, "
            f"actual: {result['actual']})"
        )

    print("--------------------------------")
    print(f"Successful scenarios: {passed}/{total}")
    print(f"Selection success rate: {success_rate:.2f}%")

    return success_rate


def save_results(results):
    """Save experimental results to a CSV file."""

    output_path = Path("evaluation/selection_results.csv")

    with output_path.open("w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "scenario",
            "expected",
            "actual",
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {output_path}")

if __name__ == "__main__":
    setup_database()
    create_evaluation_tasks()

    results = run_scenarios()

    analyse_results(results)
    save_results(results)
