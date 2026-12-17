"""Streamlit entrypoint for Ask Your Data (IPL).

The question box, chart, and SQL panel arrive with the pipeline. This screen
reads the current settings so the app boots before that work.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Lets `streamlit run` import the package before an editable install.
_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))


def main() -> None:
    """Render the placeholder home screen."""
    import streamlit as st

    from ask_your_data import __version__
    from ask_your_data.config import get_settings

    st.set_page_config(page_title="Ask Your Data · IPL", layout="wide")
    settings = get_settings()

    st.title("Ask Your Data")
    st.caption(f"IPL edition · v{__version__}")
    st.write(
        "Ask a plain-English question about IPL cricket. "
        "The app answers with a chart, a short explanation, and the SQL it ran."
    )
    st.info(
        "Pipeline coming next. "
        f"Configured provider: {settings.llm_provider} ({settings.model_name()})."
    )


main()
