from phronesis.database import initialize_database
from phronesis.models import Skill
from phronesis.repository import create_skill, get_all_skills


def test_get_all_skills_returns_saved_skills(tmp_path):
    db_path = tmp_path / "test.db"
    initialize_database(db_path)

    skill = Skill(
        id="loops",
        name="Loops",
        description="Understanding iteration.",
    )

    create_skill(skill, db_path)

    result = get_all_skills(db_path)

    assert result == [skill]
