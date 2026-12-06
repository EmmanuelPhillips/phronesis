from pathlib import Path
import csv

from phronesis.models import Task
from phronesis.task_verification import verify_task


# Experimental configuration
OUTPUT_PATH = Path("evaluation/verification_results.csv")


def create_test_task(
    task_id: str,
    code: str,
    expected_answer: str,
    task_type: str = "predict_output",
) -> Task:
    """Create a task for controlled verification testing."""

    return Task(
        id=task_id,
        title=f"Verification test {task_id}",
        description="A controlled task used to evaluate verification.",
        code=code,
        task_type=task_type,
        difficulty=1,
        expected_answer=expected_answer,
        skill_ids=["loops"],
        hints=["Review the code carefully."],
    )

def create_test_cases():
    """Create controlled cases with known expected verification outcomes."""

    return [
        {
            "name": "Valid loop",
            "task": create_test_task(
                "valid-loop",
                "for i in range(3):\n    print(i)",
                "0\n1\n2",
            ),
            "expected_valid": True,
        },
        {
            "name": "Valid conditional",
            "task": create_test_task(
                "valid-conditional",
                "x = 5\nif x > 3:\n    print('yes')",
                "yes",
            ),
            "expected_valid": True,
        },
        {
            "name": "Valid variable assignment",
            "task": create_test_task(
                "valid-variable",
                "x = 4\nx = x + 3\nprint(x)",
                "7",
            ),
            "expected_valid": True,
        },
        {
            "name": "Invalid Python syntax",
            "task": create_test_task(
                "invalid-syntax",
                "for i in range(3)\n    print(i)",
                "0\n1\n2",
            ),
            "expected_valid": False,
        },
        {
            "name": "Unsupported function",
            "task": create_test_task(
                "unsupported-function",
                "import os\nprint(os.getcwd())",
                "",
            ),
            "expected_valid": False,
        },
        {
            "name": "Attempt to overwrite built-in",
            "task": create_test_task(
                "overwrite-builtin",
                "print = 5\nprint(print)",
                "5",
            ),
            "expected_valid": False,
        },
        {
            "name": "Incorrect expected answer",
            "task": create_test_task(
                "incorrect-answer",
                "print(10 + 5)",
                "20",
            ),
            "expected_valid": False,
        },
        {
            "name": "Runtime error",
            "task": create_test_task(
                "runtime-error",
                "print(10 / 0)",
                "0",
            ),
            "expected_valid": False,
        },
        {
            "name": "Iteration limit",
            "task": create_test_task(
                "iteration-limit",
                "for i in range(100001):\n    x = i",
                "",
            ),
            "expected_valid": False,
        },
        {
            "name": "Output size limit",
            "task": create_test_task(
                "output-limit",
                'for i in range(10000):\n    print("x" * 100)',
                "",
            ),
            "expected_valid": False,
        },
        {
            "name": "Unsupported task type",
            "task": create_test_task(
                "unsupported-task-type",
                "print(1)",
                "1",
                task_type="short_answer",
            ),
            "expected_valid": False,
        },
    ]

def run_experiment():
    """Run all verification test cases and record their outcomes."""

    results = []

    for test_case in create_test_cases():
        task = test_case["task"]
        expected_valid = test_case["expected_valid"]

        try:
            verification = verify_task(task)

            actual_valid = verification.is_valid
            error = verification.error

        except ValueError as exception:
            actual_valid = False
            error = str(exception)

        passed = actual_valid == expected_valid

        results.append({
            "test_case": test_case["name"],
            "expected_valid": expected_valid,
            "actual_valid": actual_valid,
            "passed": passed,
            "error": error or "",
        })

    return results

def analyse_results(results):
    """Calculate verification accuracy and display results."""

    total = len(results)

    passed = sum(
        result["passed"]
        for result in results
    )

    accuracy = (passed / total) * 100 if total else 0

    print("\nExercise Verification Results")
    print("--------------------------------")

    for result in results:
        status = "PASS" if result["passed"] else "FAIL"

        print(
            f"{result['test_case']}: {status} "
            f"(expected: {result['expected_valid']}, "
            f"actual: {result['actual_valid']})"
        )

        if result["error"]:
            print(f"  Reason: {result['error']}")

    print("--------------------------------")
    print(f"Successful test cases: {passed}/{total}")
    print(f"Verification accuracy: {accuracy:.2f}%")

    return accuracy

def save_results(results):
    """Save verification experiment results to a CSV file."""

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_PATH.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        fieldnames = [
            "test_case",
            "expected_valid",
            "actual_valid",
            "passed",
            "error",
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nResults saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    results = run_experiment()

    analyse_results(results)
    save_results(results)
