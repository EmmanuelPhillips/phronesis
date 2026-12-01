import pytest
import sqlite3

from phronesis.database import initialize_database
from phronesis.generation_service import TaskGenerationService
from phronesis.models import Skill, Task
from phronesis.repository import create_skill, get_all_tasks
from phronesis.repository import create_learner
from phronesis.task_selector import select_next_task

class FakeGenerator:
    def __init__(self, tasks=None, error=None):
        self.tasks = tasks or []
        self.error = error
        self.calls = []

    def generate_tasks(self, **kwargs):
        self.calls.append(kwargs)

        if self.error:
            raise self.error

        return self.tasks


@pytest.fixture
def database(tmp_path):
    db_path = tmp_path / "test_phronesis.db"
    initialize_database(db_path)

    create_skill(
        Skill(
            id="code-tracing",
            name="Code Tracing",
            description="Understanding how code executes.",
        ),
        db_path,
    )

    return db_path


@pytest.fixture
def sample_task():
    return Task(
        id="generated-001",
        title="Simple Addition",
        description="Predict the output.",
        code="print(2 + 2)",
        task_type="predict_output",
        difficulty=1,
        expected_answer="4",
        skill_ids=["code-tracing"],
        hints=["Consider the addition operation."],
    )


def test_generate_and_save_persists_tasks(database, sample_task):
    generator = FakeGenerator(tasks=[sample_task])

    service = TaskGenerationService(
        generator=generator,
        db_path=database,
    )

    result = service.generate_and_save(
        topic="Python arithmetic",
        skill_ids=["code-tracing"],
        valid_skill_ids={"code-tracing"},
        difficulty=1,
        count=1,
    )

    saved_tasks = get_all_tasks(database)

    assert result == [sample_task]
    assert len(saved_tasks) == 1
    assert saved_tasks[0] == sample_task


def test_generated_task_preserves_skill_relationships(
    database,
    sample_task,
):
    generator = FakeGenerator(tasks=[sample_task])

    service = TaskGenerationService(
        generator=generator,
        db_path=database,
    )

    service.generate_and_save(
        topic="Python arithmetic",
        skill_ids=["code-tracing"],
        valid_skill_ids={"code-tracing"},
        difficulty=1,
        count=1,
    )

    saved_task = get_all_tasks(database)[0]

    assert "code-tracing" in saved_task.skill_ids


def test_generation_failure_does_not_save_tasks(
    database,
    sample_task,
):
    generator = FakeGenerator(
        tasks=[sample_task],
        error=RuntimeError("Generation failed."),
    )

    service = TaskGenerationService(
        generator=generator,
        db_path=database,
    )

    with pytest.raises(RuntimeError, match="Generation failed"):
        service.generate_and_save(
            topic="Python arithmetic",
            skill_ids=["code-tracing"],
            valid_skill_ids={"code-tracing"},
            difficulty=1,
            count=1,
        )

    assert get_all_tasks(database) == []

def test_batch_is_rolled_back_if_one_task_fails(
    database,
    sample_task,
):
    invalid_task = Task(
        id="generated-002",
        title="Unknown Skill",
        description="A task with an invalid skill reference.",
        code="print(3 + 3)",
        task_type="predict_output",
        difficulty=1,
        expected_answer="6",
        skill_ids=["unknown-skill"],
        hints=["Try adding the numbers."],
    )

    generator = FakeGenerator(
        tasks=[sample_task, invalid_task]
    )

    service = TaskGenerationService(
        generator=generator,
        db_path=database,
    )

    with pytest.raises(sqlite3.IntegrityError):
        service.generate_and_save(
            topic="Python arithmetic",
            skill_ids=["code-tracing"],
            valid_skill_ids={"code-tracing"},
            difficulty=1,
            count=2,
        )

    assert get_all_tasks(database) == []

def test_generated_task_can_be_selected_by_adaptive_selector(
    database,
    sample_task,
):
    generator = FakeGenerator(tasks=[sample_task])

    service = TaskGenerationService(
        generator=generator,
        db_path=database,
    )

    learner = create_learner(
        name="Test Learner",
        db_path=database,
    )

    service.generate_and_save(
        topic="Python arithmetic",
        skill_ids=["code-tracing"],
        valid_skill_ids={"code-tracing"},
        difficulty=1,
        count=1,
    )

    selected_task = select_next_task(
        learner_id=learner.id,
        db_path=database,
    )

    assert selected_task == sample_task
