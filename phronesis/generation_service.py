from phronesis.repository import create_tasks
from pathlib import Path

from phronesis.database import DATABASE_PATH
from phronesis.llm_generator import OllamaTaskGenerator
from phronesis.models import Task


class TaskGenerationService:
    def __init__(
        self,
        generator=None,
        db_path: Path = DATABASE_PATH,
    ):
        self.generator = generator or OllamaTaskGenerator()
        self.db_path = db_path

    def generate_and_save(
        self,
        topic: str,
        skill_ids: list[str],
        valid_skill_ids: set[str],
        difficulty: int,
        count: int = 5,
    ) -> list[Task]:
        generated_tasks = self.generator.generate_tasks(
            topic=topic,
            skill_ids=skill_ids,
            valid_skill_ids=valid_skill_ids,
            difficulty=difficulty,
            count=count,
        )

        create_tasks(generated_tasks, self.db_path)
        return generated_tasks
