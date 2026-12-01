from phronesis.repository import get_all_tasks
from phronesis.seed import seed_database


def test_seed_database_can_run_multiple_times(tmp_path):
    db_path = tmp_path / "test.db"

    seed_database(db_path)
    first_seed = get_all_tasks(db_path)

    seed_database(db_path)
    second_seed = get_all_tasks(db_path)

    assert len(first_seed) == 8
    assert second_seed == first_seed
