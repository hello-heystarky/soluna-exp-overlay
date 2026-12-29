"""The overlay's colours (SOLUNA's), and the table, scrollbar and slider styles.
The smooth widgets are in ui_main.py, drawn by ui_gfx.py."""
from tkinter import ttk

# ---- colours: SOLUNA night indigo, one moonlight violet.
BG = "#0b0b14"            # the window
SURFACE = "#14141f"       # cards
RAISED = "#242537"        # buttons, inputs
RAISED_HI = "#2e2f45"     # ...hovered
RAISED_LO = "#1b1c2a"     # ...pressed
LINE = "#26273a"          # hairlines
FG = "#f1efe9"            # main text (slightly warm, easier on the eyes than pure white)
DIM = "#a0a3b8"           # labels
FAINT = "#70738a"         # hints
ACCENT = "#b3a1ff"        # the one violet
ACCENT_HI = "#c9bcff"
ACCENT_LO = "#9a86ea"
ACCENT_SOFT = "#9f93d6"   # a quieter violet, for text next to the big number
ON_ACCENT = "#120d24"     # text on violet
GOOD = "#5fd38a"
WARN = "#ffb27a"
BAD = "#ff7a5c"
SELECT = "#2a2b40"        # a selected row

# the table
LIST_BG, LIST_BG2, LIST_PART = "#10101a", "#13131e", "#0d0d16"


def setup_ttk(root):
    """The table, the scrollbar and the slider, in the overlay's colours."""
    st = ttk.Style(root)
    st.theme_use("clam")
    st.layout("Dark.Vertical.TScrollbar", [("Vertical.Scrollbar.trough", {
        "sticky": "ns", "children": [("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})])
    st.configure("Dark.Vertical.TScrollbar", troughcolor=BG, background=RAISED_HI, bordercolor=BG,
                 lightcolor=RAISED_HI, darkcolor=RAISED_HI, relief="flat", width=10, gripcount=0)
    st.map("Dark.Vertical.TScrollbar", background=[("active", FAINT), ("pressed", DIM)])
    st.configure("Gold.Horizontal.TScale", background=ACCENT, troughcolor=RAISED, bordercolor=BG,
                 lightcolor=ACCENT, darkcolor=ACCENT, sliderthickness=14, sliderrelief="flat")
    st.map("Gold.Horizontal.TScale", background=[("active", ACCENT_HI)])
    return st
