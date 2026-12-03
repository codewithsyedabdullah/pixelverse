
import pytest

from storage.database import SnapshotDatabase


@pytest.fixture
def db(tmp_path):
    return SnapshotDatabase(tmp_path / "test.sqlite")


def test_save_and_load_snapshot(db):
    data = {"day": 5, "weather": "sunny"}

    db.save_snapshot("test_world", data)

    assert db.load_snapshot("test_world") == data


def test_save_replaces_existing_snapshot(db):
    db.save_snapshot("world", {"day": 1})
    db.save_snapshot("world", {"day": 2})

    assert db.load_snapshot("world") == {"day": 2}


def test_load_missing_snapshot(db):
    assert db.load_snapshot("missing") is None


def test_delete_snapshot(db):
    db.save_snapshot("world", {"day": 1})

    assert db.delete_snapshot("world") is True
    assert db.load_snapshot("world") is None
    assert db.delete_snapshot("world") is False


def test_list_snapshots(db):
    db.save_snapshot("world1", {"day": 1})
    db.save_snapshot("world2", {"day": 2})

    names = {item["name"] for item in db.list_snapshots()}

    assert names == {"world1", "world2"}


def test_clear_snapshots(db):
    db.save_snapshot("world1", {"day": 1})
    db.save_snapshot("world2", {"day": 2})

    assert db.clear_snapshots() == 2
    assert db.list_snapshots() == []


def test_empty_snapshot_name_rejected(db):
    with pytest.raises(ValueError):
        db.save_snapshot("", {"day": 1})


def test_non_dictionary_data_rejected(db):
    with pytest.raises(TypeError):
        db.save_snapshot("world", "invalid data")
