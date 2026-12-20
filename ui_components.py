from html import escape
from pathlib import Path

import streamlit as st

from music_config import short_chord_label


ICON_PATH = Path(__file__).parent / "assets" / "ghostwriter-mark-quaver.svg"
USER_ICON_PATH = Path(__file__).parent / "assets" / "ghostwriter-user.svg"


def apply_theme():
    st.html(Path(__file__).parent / "assets" / "studio.css")


def show_workspace_heading(title, description, *, hero=False):
    style = "gw-heading gw-heading--hero" if hero else "gw-heading"
    st.html(
        f'<div class="{style}">'
        f'<h1>{escape(title)}</h1>'
        f'<p>{escape(description)}</p>'
        '</div>'
    )


def show_brand_header():
    # small logo so the sidebar does not feel crowded
    icon_svg = ICON_PATH.read_text(encoding="utf-8")

    st.html(
        f"""
        <div class="gw-brand">
            <div class="gw-logo-mark">{icon_svg}</div>
            <div>
                <p class="gw-title">GhostWriter</p>
                <p class="gw-tagline">Songwriting studio</p>
            </div>
        </div>
        """,
    )


def show_section_label(text):
    # quieter than a markdown heading, so panels sit below the page title
    st.markdown(
        f'<p class="gw-section-label">{escape(text)}</p>',
        unsafe_allow_html=True,
    )


def show_fact_card(facts):
    # facts is a list of (label, value, has_value) so blanks can read quieter
    rows = []
    for label, value, has_value in facts:
        modifier = "" if has_value else " is-empty"
        rows.append(
            f'<div class="gw-fact">'
            f'<p class="gw-fact-label">{escape(label)}</p>'
            f'<p class="gw-fact-value{modifier}">{escape(str(value))}</p>'
            f"</div>"
        )

    st.markdown(
        f'<div class="gw-card">{"".join(rows)}</div>',
        unsafe_allow_html=True,
    )


def show_empty_state(message):
    st.markdown(
        f'<div class="gw-empty">{escape(message)}</div>',
        unsafe_allow_html=True,
    )


def show_progression_chords(progression):
    # chips wrap on their own, where fixed columns broke chord names mid-word
    chips = []
    for index, chord_name in enumerate(progression):
        chips.append(
            '<span class="gw-chip">'
            f'<span class="gw-chip-index">{index + 1}</span>'
            f"{escape(chord_name)}</span>"
        )

    st.markdown(
        f'<div class="gw-chips">{"".join(chips)}</div>',
        unsafe_allow_html=True,
    )


def show_add_chord_buttons(chords, key_prefix):
    # quick buttons for adding chords
    chord_columns = st.columns(4)

    for index, chord_name in enumerate(chords):
        # streamlit needs every button to have its own key
        button_key = f"{key_prefix}_{index}_{chord_name}"

        with chord_columns[index % 4]:
            # the button shows a short label so long names do not wrap and
            # blow up the row height, but the full name is what gets stored
            if st.button(
                short_chord_label(chord_name),
                key=button_key,
                use_container_width=True,
            ):
                st.session_state.progression.append(chord_name)
                st.rerun()
