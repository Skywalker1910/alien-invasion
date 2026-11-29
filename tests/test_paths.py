"""Asset and save locations for source checkouts vs installed copies."""
import os

from invasion import paths, storage


def test_source_checkout_uses_repo_assets_and_save_folder(monkeypatch):
    monkeypatch.delenv(paths.SAVE_ENV, raising=False)
    assert not paths.IS_BUNDLED
    assert os.path.isfile(os.path.join(paths.ASSET_DIR, "flags", "countries.json"))
    assert paths.save_dir() == os.path.join(paths.ROOT, "save")


def test_installed_copies_save_in_the_user_data_folder(monkeypatch):
    monkeypatch.delenv(paths.SAVE_ENV, raising=False)
    monkeypatch.setattr(paths, "IS_BUNDLED", True)
    folder = paths.save_dir()
    assert folder == paths.user_data_dir()
    assert not folder.startswith(paths.ROOT)


def test_save_folder_override(monkeypatch, tmp_path):
    monkeypatch.setenv(paths.SAVE_ENV, str(tmp_path))
    store = storage.SQLiteStore()
    store.add_score("Nova", "in", 10, 1)
    store.db.close()
    assert (tmp_path / storage.DB_NAME).is_file()
