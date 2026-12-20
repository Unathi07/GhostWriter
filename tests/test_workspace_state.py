from pathlib import Path

from streamlit.testing.v1 import AppTest


def test_song_text_survives_switching_workspaces(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'ghostwriter.db'}")
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    app = AppTest.from_file(str(app_path)).run()
    idea = "A song about the last train home."
    notes = "The lights went out before I could say it."

    app.text_area(key="song_brief").set_value(idea).run()
    app.radio(key="workspace").set_value("Lyrics").run()
    app.text_area(key="song_notes").set_value(notes).run()
    app.radio(key="workspace").set_value("Ghost").run()

    assert app.text_area(key="song_brief").value == idea

    app.radio(key="workspace").set_value("Lyrics").run()

    assert app.text_area(key="song_notes").value == notes
    assert not app.exception
