import pytest
from todo.storage import init_db, add_task, get_all_tasks, complete_task
from todo.models import Task

@pytest.fixture(autouse=True)
def setup_db(tmp_path, monkeypatch):
    monkeypatch.setattr("todo.storage.DB_PATH", str(tmp_path / "test.db"))
    init_db()

def test_add_task():
    task_id = add_task(Task(title="Učiti Python"))
    assert task_id == 1

def test_list_tasks():
    add_task(Task(title="Zadatak 1"))
    add_task(Task(title="Zadatak 2"))
    tasks = get_all_tasks()
    assert len(tasks) == 2

def test_complete_task():
    task_id = add_task(Task(title="Završi projekt"))
    assert complete_task(task_id)
    tasks = get_all_tasks(filter_done=True)
    assert tasks[0].done is True
