from datetime import datetime
from pathlib import Path

import streamlit as st


ROOT = Path.cwd()

st.set_page_config(
    page_title="FileFlow",
    page_icon="file",
    layout="wide",
    initial_sidebar_state="collapsed",
)


st.markdown(
    """
<style>
    :root {
        --bg: #050505;
        --panel: rgba(16, 16, 16, 0.78);
        --panel-strong: rgba(24, 24, 24, 0.92);
        --ink: #f8f8f5;
        --soft: #b7b7ae;
        --muted: #73736c;
        --line: rgba(255, 255, 255, 0.1);
        --line-hot: rgba(255, 255, 255, 0.58);
        --glow: rgba(255, 255, 255, 0.32);
        --danger: #ff674d;
        --ok: #dfffe8;
        --radius: 8px;
    }

    * {
        letter-spacing: 0;
    }

    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stAppViewBlockContainer"], [data-testid="stMainBlockContainer"], .block-container, div.block-container, main.ff-shell {
        margin: 0 !important;
        padding: 0 !important;
        min-height: 100% !important;
    }

    /* --- Fix: collapse ALL reserved top space across Streamlit versions --- */
    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stStatusWidget"],
    [data-testid="stAppDeployButton"] {
        display: none !important;
        height: 0 !important;
        min-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stAppViewBlockContainer"],
    [data-testid="stMainBlockContainer"] {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }

    .block-container,
    div.block-container {
        padding-top: 0 !important;
        margin-top: 0 !important;
        max-width: 1280px;
    }

    main.ff-shell {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    /* --- end fix --- */

    .block-container {
        padding-left: 2rem;
        padding-right: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: rgba(8, 8, 8, 0.86);
        border-right: 1px solid var(--line);
        backdrop-filter: blur(22px);
    }

    h1, h2, h3, p, label, span {
        color: var(--ink);
    }

    h1 {
        font-size: clamp(3rem, 7vw, 7.2rem) !important;
        font-weight: 780 !important;
        line-height: 0.86 !important;
        margin: 0 !important;
    }

    .ff-shell {
        min-height: calc(100vh - 5.2rem);
        display: grid;
        gap: 1rem;
    }

    .ff-topbar {
        align-items: center;
        border: 1px solid var(--line);
        border-radius: var(--radius);
        background: rgba(6, 6, 6, 0.86);
        display: flex;
        justify-content: space-between;
        padding: 0.8rem 0.9rem;
        position: sticky;
        top: 0 !important;
        z-index: 20;
        backdrop-filter: blur(18px);
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
    }

    .ff-brand {
        align-items: center;
        display: flex;
        gap: 0.75rem;
        font-weight: 760;
    }

    .ff-file-logo {
        align-items: center;
        background: linear-gradient(145deg, #fbfbf7 0%, #c9c9c2 100%);
        border-radius: 5px;
        color: #050505;
        display: inline-flex;
        height: 2.1rem;
        justify-content: center;
        position: relative;
        width: 2.1rem;
        box-shadow: 0 0 24px rgba(255, 255, 255, 0.2);
        clip-path: polygon(0 0, 70% 0, 100% 30%, 100% 100%, 0 100%);
    }

    .ff-file-logo:before {
        background: rgba(5, 5, 5, 0.36);
        content: "";
        height: 0.68rem;
        position: absolute;
        right: 0;
        top: 0;
        width: 0.68rem;
        clip-path: polygon(0 0, 100% 100%, 0 100%);
    }

    .ff-file-logo:after {
        background:
            linear-gradient(rgba(5, 5, 5, 0.42), rgba(5, 5, 5, 0.42)) 0 0 / 0.86rem 1px no-repeat,
            linear-gradient(rgba(5, 5, 5, 0.28), rgba(5, 5, 5, 0.28)) 0 0.34rem / 1.08rem 1px no-repeat,
            linear-gradient(rgba(5, 5, 5, 0.2), rgba(5, 5, 5, 0.2)) 0 0.68rem / 0.72rem 1px no-repeat;
        content: "";
        height: 0.78rem;
        left: 0.48rem;
        position: absolute;
        top: 0.8rem;
        width: 1.08rem;
    }

    .ff-hero {
        align-items: start;
        border: 1px solid var(--line);
        border-radius: var(--radius);
        background:
            linear-gradient(115deg, rgba(255, 255, 255, 0.105), rgba(255, 255, 255, 0.022) 48%, rgba(255, 255, 255, 0.075)),
            rgba(12, 12, 12, 0.82);
        display: grid;
        grid-template-columns: minmax(0, 1.28fr) minmax(280px, 0.72fr);
        gap: 1.25rem;
        min-height: 23rem;
        overflow: hidden;
        padding: clamp(1.15rem, 3vw, 2.2rem);
        position: relative;
        backdrop-filter: blur(20px);
    }

    .ff-hero:before {
        background:
            linear-gradient(rgba(255, 255, 255, 0.055) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 255, 255, 0.055) 1px, transparent 1px);
        background-size: 54px 54px;
        content: "";
        inset: 0;
        mask-image: linear-gradient(to bottom, rgba(0, 0, 0, 0.75), transparent 80%);
        pointer-events: none;
        position: absolute;
    }

    .ff-hero > * {
        position: relative;
        z-index: 1;
    }

    .ff-kicker {
        color: var(--soft);
        font-size: 0.76rem;
        font-weight: 760;
        margin-bottom: 0.85rem;
        text-transform: uppercase;
    }

    .ff-lede {
        color: var(--soft);
        font-size: clamp(1rem, 1.4vw, 1.18rem);
        line-height: 1.65;
        margin: 1.2rem 0 0;
        max-width: 47rem;
    }

    .ff-stat-grid {
        display: grid;
        gap: 0.7rem;
    }

    .ff-stat {
        background: rgba(255, 255, 255, 0.055);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        padding: 0.95rem 1rem;
        transition: transform 180ms ease, border-color 180ms ease, box-shadow 180ms ease, background 180ms ease;
    }

    .ff-stat:hover {
        background: rgba(255, 255, 255, 0.09);
        border-color: var(--line-hot);
        box-shadow: 0 0 32px var(--glow);
        transform: translateY(-3px);
    }

    .ff-stat span {
        color: var(--muted);
        display: block;
        font-size: 0.78rem;
        margin-bottom: 0.25rem;
    }

    .ff-stat strong {
        color: var(--ink);
        display: block;
        font-size: 1.45rem;
        line-height: 1;
    }

    .ff-section-title {
        color: var(--ink);
        font-size: 1.02rem;
        font-weight: 760;
        margin: 0 0 0.24rem;
    }

    .ff-section-copy {
        color: var(--muted);
        font-size: 0.9rem;
        line-height: 1.55;
        margin: 0 0 1.05rem;
    }

    .ff-file-list {
        display: grid;
        gap: 0.55rem;
        margin-top: 0.65rem;
    }

    .ff-file-row {
        align-items: center;
        background: rgba(255, 255, 255, 0.045);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        display: flex;
        gap: 1rem;
        justify-content: space-between;
        min-height: 2.9rem;
        padding: 0.72rem 0.85rem;
        transition: transform 170ms ease, background 170ms ease, border-color 170ms ease, box-shadow 170ms ease;
    }

    .ff-file-row:hover {
        background: rgba(255, 255, 255, 0.09);
        border-color: var(--line-hot);
        box-shadow: 0 0 26px var(--glow);
        transform: translateX(5px);
    }

    .ff-file-row strong {
        color: var(--ink);
        font-size: 0.92rem;
        overflow-wrap: anywhere;
    }

    .ff-file-row span {
        color: var(--muted);
        flex: 0 0 auto;
        font-size: 0.76rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        background: rgba(255, 255, 255, 0.045);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        gap: 0.2rem;
        padding: 0.28rem;
        margin-bottom: 1rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 6px;
        color: var(--muted);
        font-weight: 720;
        min-height: 3rem;
        padding: 0.78rem 1.1rem;
        transition: background 170ms ease, color 170ms ease, transform 170ms ease, box-shadow 170ms ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.09);
        box-shadow: 0 0 14px rgba(255, 255, 255, 0.12);
        color: var(--ink);
        transform: translateY(-1px);
    }

    .stTabs [aria-selected="true"] {
        background: rgba(255, 255, 255, 0.12) !important;
        border: 1px solid rgba(255, 255, 255, 0.34) !important;
        color: #ffffff !important;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.1), 0 0 18px rgba(255, 255, 255, 0.14);
    }

    div[data-testid="stVerticalBlock"] > div:has(> div.ff-card-anchor) {
        background: var(--panel);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.055), 0 22px 60px rgba(0, 0, 0, 0.28);
        padding: 1.2rem;
        transition: transform 190ms ease, border-color 190ms ease, box-shadow 190ms ease, background 190ms ease;
        backdrop-filter: blur(20px);
    }

    div[data-testid="stVerticalBlock"] > div:has(> div.ff-card-anchor):hover {
        background: var(--panel-strong);
        border-color: var(--line-hot);
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08), 0 0 38px var(--glow), 0 26px 70px rgba(0, 0, 0, 0.35);
        transform: translateY(-4px);
    }

    .stTextInput input,
    .stTextArea textarea {
        background: rgba(0, 0, 0, 0.36) !important;
        border: 1px solid var(--line) !important;
        border-radius: var(--radius) !important;
        color: var(--ink) !important;
        caret-color: var(--ink);
        transition: transform 170ms ease, border-color 170ms ease, box-shadow 170ms ease, background 170ms ease;
    }

    .stTextInput input:hover,
    .stTextArea textarea:hover {
        background: rgba(255, 255, 255, 0.055) !important;
        border-color: rgba(255, 255, 255, 0.3) !important;
        box-shadow: 0 0 16px rgba(255, 255, 255, 0.12);
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        background: rgba(255, 255, 255, 0.075) !important;
        border-color: rgba(255, 255, 255, 0.82) !important;
        box-shadow: 0 0 0 4px rgba(255, 255, 255, 0.1), 0 0 28px rgba(255, 255, 255, 0.2) !important;
        transform: translateY(-1px);
    }

    .stButton > button {
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.34);
        border-radius: var(--radius);
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08), 0 0 18px rgba(255, 255, 255, 0.08);
        color: #ffffff;
        font-weight: 800;
        min-height: 3.15rem;
        transition: transform 150ms ease, box-shadow 150ms ease, background 150ms ease, border-color 150ms ease;
    }

    .stButton > button:hover {
        background: rgba(255, 255, 255, 0.13);
        border-color: rgba(255, 255, 255, 0.82);
        box-shadow: 0 0 24px rgba(255, 255, 255, 0.24), 0 18px 36px rgba(0, 0, 0, 0.35);
        color: #ffffff;
        transform: translateY(-2px);
    }

    .stButton > button:active {
        background: rgba(255, 255, 255, 0.1);
        box-shadow: 0 0 14px rgba(255, 255, 255, 0.14);
        transform: translateY(0) scale(0.985);
    }

    .stRadio [role="radiogroup"] {
        background: rgba(255, 255, 255, 0.045);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        padding: 0.35rem;
    }

    .stRadio label,
    .stCheckbox label {
        border-radius: 6px;
        transition: background 160ms ease, box-shadow 160ms ease, transform 160ms ease;
    }

    .stRadio label:hover,
    .stCheckbox label:hover {
        background: rgba(255, 255, 255, 0.08);
        box-shadow: 0 0 18px rgba(255, 255, 255, 0.14);
        transform: translateY(-1px);
    }

    div[data-testid="stAlert"] {
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid var(--line);
        border-radius: var(--radius);
        color: var(--ink);
    }

    .stCodeBlock pre {
        background: rgba(0, 0, 0, 0.62) !important;
        border: 1px solid var(--line) !important;
        border-radius: var(--radius) !important;
        color: var(--ink) !important;
    }

    .ff-footer {
        color: var(--muted);
        font-size: 0.82rem;
        padding: 0.9rem 0 0;
        text-align: center;
    }

    @media (max-width: 850px) {
        .block-container {
            padding-left: 0.8rem !important;
            padding-right: 0.8rem !important;
            padding-bottom: 2rem !important;
        }

        .ff-topbar,
        .ff-hero {
            grid-template-columns: 1fr;
        }

        .ff-hero {
            min-height: auto;
        }

        .ff-topbar {
            align-items: flex-start;
            display: grid;
            gap: 0.75rem;
            top: 0 !important;
        }
    }
</style>
""",
    unsafe_allow_html=True,
)


def visible_files():
    return sorted(
        [path for path in ROOT.iterdir() if path.is_file() and not path.name.startswith(".")],
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )


def format_size(size):
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


def file_meta(path):
    changed = datetime.fromtimestamp(path.stat().st_mtime).strftime("%b %d, %H:%M")
    return f"{format_size(path.stat().st_size)} · {changed}"


def workspace_path(name):
    return ROOT / name.strip()


def card_intro(title, copy):
    st.markdown('<div class="ff-card-anchor"></div>', unsafe_allow_html=True)
    st.markdown(f'<p class="ff-section-title">{title}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="ff-section-copy">{copy}</p>', unsafe_allow_html=True)


def rerun():
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()


files = visible_files()
total_size = sum(path.stat().st_size for path in files)
latest = files[0].name if files else "None yet"

with st.sidebar:
    st.markdown("### FileFlow")
    st.caption("Dark minimalist workspace for your first Python UI project.")
    st.divider()
    st.caption(str(ROOT))
    st.markdown("**Recent files**")
    if files:
        sidebar_rows = ['<div class="ff-file-list">']
        for path in files[:7]:
            sidebar_rows.append(
                f'<div class="ff-file-row"><strong>{path.name}</strong><span>{format_size(path.stat().st_size)}</span></div>'
            )
        sidebar_rows.append("</div>")
        st.markdown("".join(sidebar_rows), unsafe_allow_html=True)
    else:
        st.info("Create your first file.")

st.markdown('<main class="ff-shell">', unsafe_allow_html=True)
st.markdown(
    """
<nav class="ff-topbar">
    <div class="ff-brand"><span class="ff-file-logo" aria-hidden="true"></span><span>FileFlow</span></div>
</nav>
""",
    unsafe_allow_html=True,
)

st.markdown(
    f"""
<section class="ff-hero">
    <div>
        <div class="ff-kicker">Built to feel sharp from the first click</div>
        <h1>FileFlow</h1>
        <p class="ff-lede">
            A dark, minimal file manager for creating, previewing, editing, renaming,
            and deleting your workspace files without noise.
        </p>
    </div>
    <div class="ff-stat-grid">
        <div class="ff-stat"><span>Files tracked</span><strong>{len(files)}</strong></div>
        <div class="ff-stat"><span>Total size</span><strong>{format_size(total_size)}</strong></div>
        <div class="ff-stat"><span>Latest file</span><strong>{latest}</strong></div>
    </div>
</section>
""",
    unsafe_allow_html=True,
)

create_tab, preview_tab, edit_tab, delete_tab = st.tabs(["Create", "Preview", "Edit", "Delete"])

with create_tab:
    left, right = st.columns([0.92, 1.08], gap="large")
    with left:
        card_intro("Create", "Start a new file in the current workspace.")
        create_name = st.text_input("File name", placeholder="my_first_project.txt", key="create_name")
        if st.button("Create file", use_container_width=True, key="create_button"):
            if not create_name.strip():
                st.warning("Enter a file name first.")
            else:
                try:
                    path = workspace_path(create_name)
                    if path.exists():
                        st.error("A file with this name already exists.")
                    else:
                        path.write_text(st.session_state.get("create_content", ""))
                        st.success(f"{path.name} created.")
                        rerun()
                except Exception as error:
                    st.error(f"Error: {error}")
    with right:
        card_intro("Content", "Write the first version before creating the file.")
        st.text_area(
            "New file content",
            height=270,
            placeholder="Write something excellent...",
            key="create_content",
        )

with preview_tab:
    left, right = st.columns([0.85, 1.15], gap="large")
    with left:
        card_intro("Preview", "Open any local file and read it in a clean code pane.")
        preview_name = st.text_input("File name", placeholder=latest if files else "notes.txt", key="preview_name")
        load_preview = st.button("Preview file", use_container_width=True, key="preview_button")
    with right:
        card_intro("Reader", "Loaded content appears here.")
        if load_preview:
            if not preview_name.strip():
                st.warning("Enter a file name first.")
            else:
                try:
                    path = workspace_path(preview_name)
                    if path.exists():
                        st.success(f"Loaded {path.name}.")
                        st.code(path.read_text(), language=None)
                    else:
                        st.error("File not found.")
                except Exception as error:
                    st.error(f"Error: {error}")
        else:
            st.info("Choose a file and press Preview file.")

with edit_tab:
    left, right = st.columns([0.9, 1.1], gap="large")
    with left:
        card_intro("Edit", "Rename, append, or overwrite a file with one focused control.")
        edit_name = st.text_input("File name", placeholder=latest if files else "notes.txt", key="edit_name")
        edit_mode = st.radio(
            "Mode",
            ["Append", "Overwrite", "Rename"],
            horizontal=True,
            key="edit_mode",
        )
    with right:
        if edit_mode == "Rename":
            card_intro("Rename", "Give the file a better name.")
            new_name = st.text_input("New name", placeholder="final_version.txt", key="rename_name")
            if st.button("Rename file", use_container_width=True, key="rename_button"):
                if not edit_name.strip() or not new_name.strip():
                    st.warning("Enter both file names.")
                else:
                    try:
                        old_path = workspace_path(edit_name)
                        new_path = workspace_path(new_name)
                        if not old_path.exists():
                            st.error("Original file not found.")
                        elif new_path.exists():
                            st.error("A file with the new name already exists.")
                        else:
                            old_path.rename(new_path)
                            st.success(f"Renamed to {new_path.name}.")
                            rerun()
                    except Exception as error:
                        st.error(f"Error: {error}")
        else:
            card_intro("Write", "Append adds to the file. Overwrite replaces everything.")
            edit_content = st.text_area(
                "Content",
                height=250,
                placeholder="Add the next line...",
                key="edit_content",
            )
            if st.button("Save changes", use_container_width=True, key="save_button"):
                if not edit_name.strip():
                    st.warning("Enter a file name first.")
                elif not edit_content:
                    st.warning("Enter content to save.")
                else:
                    try:
                        path = workspace_path(edit_name)
                        if not path.exists():
                            st.error("File not found.")
                        else:
                            if edit_mode == "Append":
                                prefix = "\n" if path.stat().st_size else ""
                                with open(path, "a") as file:
                                    file.write(prefix + edit_content)
                            else:
                                path.write_text(edit_content)
                            st.success(f"{edit_mode} complete for {path.name}.")
                            rerun()
                    except Exception as error:
                        st.error(f"Error: {error}")

with delete_tab:
    left, right = st.columns([0.88, 1.12], gap="large")
    with left:
        card_intro("Delete", "Remove a file only after a clear confirmation.")
        delete_name = st.text_input("File name", placeholder=latest if files else "old.txt", key="delete_name")
        confirmed = st.checkbox("I understand this cannot be undone", key="delete_confirm")
        if st.button("Delete file", use_container_width=True, key="delete_button"):
            if not delete_name.strip():
                st.warning("Enter a file name first.")
            elif not confirmed:
                st.warning("Confirm deletion first.")
            else:
                try:
                    path = workspace_path(delete_name)
                    if path.exists():
                        path.unlink()
                        st.success(f"{path.name} deleted.")
                        rerun()
                    else:
                        st.error("File not found.")
                except Exception as error:
                    st.error(f"Error: {error}")
    with right:
        card_intro("Workspace", "Double-check exact names before deleting.")
        refreshed_files = visible_files()
        if refreshed_files:
            rows = ['<div class="ff-file-list">']
            for path in refreshed_files[:12]:
                rows.append(
                    f'<div class="ff-file-row"><strong>{path.name}</strong><span>{file_meta(path)}</span></div>'
                )
            rows.append("</div>")
            st.markdown("".join(rows), unsafe_allow_html=True)
        else:
            st.info("No files found yet.")

st.markdown('<div class="ff-footer">Built with Python and Streamlit · FileFlow 2026 · Made with ❤️ by Aryan</div>', unsafe_allow_html=True)
st.markdown("</main>", unsafe_allow_html=True)
