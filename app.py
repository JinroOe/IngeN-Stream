"""
╔═══════════════════════════════════════════════════════════════════╗
║  CODEFORGE v2.0  —  INGEN SYSTEMS WORKSTATION  [STREAMLIT ED.]   ║
║  Visual Program Composer  /  Node-Based CodeGen Engine            ║
╚═══════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import json
import uuid
import re
from datetime import datetime
from collections import defaultdict, deque
from pathlib import Path

# ───────────────────────────────────────────────────────────────────
#  PAGE CONFIG
# ───────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CodeForge v2.0 — INGEN Systems",
    page_icon="⚙",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ───────────────────────────────────────────────────────────────────
#  GLOBAL CSS — CRT/Phosphor terminal aesthetic
# ───────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700&display=swap');

:root {
    --bg:           #050805;
    --bg-panel:     #0a0f0a;
    --bg-card:      #0d140d;
    --bg-hover:     #142014;
    --border:       #1a2e1a;
    --border-b:     #2a5a2a;
    --amber:        #ffb000;
    --amber-dim:    #7a5500;
    --green:        #00ff41;
    --green-dim:    #004d14;
    --green-mid:    #00b32d;
    --green-b:      #80ff9f;
    --red:          #ff3030;
    --cyan:         #00e5ff;
    --white:        #c8ffc8;
    --white-dim:    #4a664a;
    --flow:         #ff00aa;
    --fn-col:       #00ff41;
    --var-col:      #ffb000;
    --ctrl-col:     #00e5ff;
}

/* ─── Global reset ─────────────────────────────────────────────── */
html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', 'Courier New', monospace !important;
}
.stApp { background-color: var(--bg) !important; }
.main .block-container { padding-top: 0.5rem; padding-bottom: 0.5rem; }

/* ─── Sidebar ───────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background-color: var(--bg-panel) !important;
    border-right: 1px solid var(--border-b) !important;
}
[data-testid="stSidebar"] * { color: var(--green) !important; }

/* ─── Headers ───────────────────────────────────────────────────── */
h1,h2,h3 { font-family: 'Orbitron', monospace !important; }
h1 { color: var(--amber) !important; font-size: 1.1rem !important; letter-spacing: 3px; }
h2 { color: var(--green) !important; font-size: 0.9rem !important; letter-spacing: 2px; }
h3 { color: var(--cyan) !important; font-size: 0.8rem !important; letter-spacing: 1px; }

/* ─── Buttons ───────────────────────────────────────────────────── */
.stButton > button {
    background-color: var(--green-dim) !important;
    color: var(--green) !important;
    border: 1px solid var(--border-b) !important;
    border-radius: 2px !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.75rem !important;
    font-weight: bold !important;
    letter-spacing: 1px !important;
    padding: 0.3rem 0.8rem !important;
    transition: all 0.15s ease !important;
}
.stButton > button:hover {
    background-color: var(--border-b) !important;
    color: var(--green-b) !important;
    border-color: var(--green-b) !important;
    box-shadow: 0 0 8px var(--green-dim) !important;
}

/* ─── Selectbox / Inputs ─────────────────────────────────────────── */
.stSelectbox > div > div,
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background-color: var(--bg-card) !important;
    color: var(--green) !important;
    border: 1px solid var(--border-b) !important;
    border-radius: 2px !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.8rem !important;
}
.stSelectbox [data-baseweb="select"] { background-color: var(--bg-card) !important; }
.stSelectbox svg { fill: var(--green) !important; }
.stTextInput label, .stSelectbox label, .stTextArea label {
    color: var(--amber) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.75rem !important;
}

/* ─── File uploader ─────────────────────────────────────────────── */
[data-testid="stFileUploader"] {
    background-color: var(--bg-card) !important;
    border: 1px dashed var(--border-b) !important;
    border-radius: 2px !important;
}
[data-testid="stFileUploader"] * { color: var(--white-dim) !important; }

/* ─── Tabs ─────────────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background-color: var(--bg-panel) !important;
    border-bottom: 1px solid var(--border-b) !important;
    gap: 0;
}
.stTabs [data-baseweb="tab"] {
    background-color: var(--bg-panel) !important;
    color: var(--white-dim) !important;
    border: 1px solid var(--border) !important;
    border-bottom: none !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.75rem !important;
    padding: 0.4rem 1rem !important;
}
.stTabs [aria-selected="true"] {
    background-color: var(--bg) !important;
    color: var(--amber) !important;
    border-color: var(--amber-dim) !important;
}
.stTabs [data-baseweb="tab-panel"] {
    background-color: var(--bg) !important;
    border: 1px solid var(--border-b) !important;
    padding: 0.5rem !important;
}

/* ─── Expander ──────────────────────────────────────────────────── */
.streamlit-expanderHeader {
    background-color: var(--bg-card) !important;
    color: var(--amber) !important;
    border: 1px solid var(--border) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.8rem !important;
}
.streamlit-expanderContent {
    background-color: var(--bg-panel) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
}

/* ─── Code blocks ────────────────────────────────────────────────── */
.stCode, code, pre {
    background-color: var(--bg-panel) !important;
    color: var(--green) !important;
    border: 1px solid var(--border-b) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.8rem !important;
}

/* ─── Metrics ────────────────────────────────────────────────────── */
[data-testid="metric-container"] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border-b) !important;
    padding: 0.4rem !important;
    border-radius: 2px !important;
}
[data-testid="metric-container"] label {
    color: var(--amber) !important;
    font-size: 0.7rem !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--green) !important;
    font-size: 1.2rem !important;
}

/* ─── Info/success/warning boxes ─────────────────────────────────── */
.stAlert {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border-b) !important;
    color: var(--green) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 0.8rem !important;
}

/* ─── Divider ────────────────────────────────────────────────────── */
hr { border-color: var(--border-b) !important; margin: 0.4rem 0 !important; }

/* ─── Custom components ──────────────────────────────────────────── */
.forge-header {
    background: linear-gradient(90deg, var(--bg-panel) 0%, #0d1a0d 100%);
    border: 1px solid var(--border-b);
    border-top: 2px solid var(--amber);
    padding: 0.6rem 1rem;
    margin-bottom: 0.5rem;
    font-family: 'Orbitron', monospace;
}
.forge-header h1 { margin: 0; font-size: 0.95rem; color: var(--amber); letter-spacing: 4px; }
.forge-header small { color: var(--white-dim); font-size: 0.65rem; letter-spacing: 2px; }

.node-fn {
    background-color: var(--bg-card);
    border-left: 3px solid var(--fn-col);
    border: 1px solid #00ff4133;
    padding: 0.5rem 0.7rem;
    margin: 0.25rem 0;
    cursor: pointer;
    transition: all 0.1s;
    position: relative;
}
.node-fn:hover { background-color: var(--bg-hover); border-left-color: var(--green-b); }
.node-fn .name { color: var(--fn-col); font-weight: bold; font-size: 0.82rem; }
.node-fn .meta { color: var(--white-dim); font-size: 0.68rem; }
.node-fn .badge-fn { color: var(--fn-col); background: #00ff4111; border: 1px solid #00ff4133; padding: 1px 4px; font-size: 0.6rem; }

.node-var {
    background-color: var(--bg-card);
    border-left: 3px solid var(--var-col);
    border: 1px solid #ffb00033;
    padding: 0.5rem 0.7rem;
    margin: 0.25rem 0;
}
.node-var .name { color: var(--var-col); font-weight: bold; font-size: 0.82rem; }
.node-var .meta { color: var(--white-dim); font-size: 0.68rem; }

.canvas-block-fn {
    background-color: var(--bg-card);
    border-left: 4px solid var(--fn-col);
    border: 1px solid #00ff4155;
    border-radius: 3px;
    padding: 0.6rem 0.8rem;
    margin: 0.3rem 0;
}
.canvas-block-var {
    background-color: var(--bg-card);
    border-left: 4px solid var(--var-col);
    border: 1px solid #ffb00055;
    border-radius: 3px;
    padding: 0.6rem 0.8rem;
    margin: 0.3rem 0;
}
.canvas-block-ctrl {
    background-color: var(--bg-card);
    border-left: 4px solid var(--ctrl-col);
    border: 1px solid #00e5ff55;
    border-radius: 3px;
    padding: 0.6rem 0.8rem;
    margin: 0.3rem 0;
}
.canvas-block-title { font-weight: bold; font-size: 0.85rem; }
.canvas-block-sub { color: var(--white-dim); font-size: 0.7rem; margin-top: 2px; }

.port-flow { color: var(--flow); font-size: 0.7rem; }
.port-data { color: var(--cyan); font-size: 0.7rem; }

.status-bar {
    background-color: var(--bg-panel);
    border-top: 1px solid var(--border);
    border: 1px solid var(--border);
    padding: 0.3rem 1rem;
    font-size: 0.7rem;
    color: var(--amber-dim);
    font-family: 'Share Tech Mono', monospace;
    margin-top: 0.5rem;
}

.crt-box {
    position: relative;
    overflow: hidden;
}
.crt-box::after {
    content: '';
    position: absolute;
    inset: 0;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 2px,
        rgba(0,0,0,0.15) 2px,
        rgba(0,0,0,0.15) 4px
    );
    pointer-events: none;
}

.conn-arrow {
    color: var(--flow);
    font-size: 1.1rem;
    text-align: center;
    padding: 2px;
    display: block;
}
.conn-data-arrow {
    color: var(--cyan);
    font-size: 0.8rem;
}

.tag-chip {
    display: inline-block;
    background: var(--green-dim);
    color: var(--green);
    border: 1px solid var(--border-b);
    border-radius: 2px;
    padding: 1px 5px;
    font-size: 0.65rem;
    margin: 1px 2px;
}

.section-header {
    color: var(--amber);
    font-family: 'Orbitron', monospace;
    font-size: 0.75rem;
    letter-spacing: 2px;
    border-bottom: 1px solid var(--border-b);
    padding-bottom: 0.3rem;
    margin-bottom: 0.5rem;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--green-dim); border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: var(--green-mid); }

/* Fix for selectbox popup */
[data-baseweb="popover"], [data-baseweb="menu"] {
    background-color: var(--bg-panel) !important;
    border: 1px solid var(--border-b) !important;
}
[data-baseweb="option"] { background-color: var(--bg-panel) !important; color: var(--green) !important; }
[data-baseweb="option"]:hover { background-color: var(--green-dim) !important; }

/* Checkbox */
.stCheckbox label { color: var(--green) !important; font-size: 0.78rem !important; }
</style>
""", unsafe_allow_html=True)


# ───────────────────────────────────────────────────────────────────
#  SESSION STATE INIT
# ───────────────────────────────────────────────────────────────────
def init_state():
    if 'library' not in st.session_state:
        st.session_state.library = {'functions': [], 'variables': [], 'metadata': {}}
    if 'canvas_blocks' not in st.session_state:
        st.session_state.canvas_blocks = []  # list of dicts
    if 'connections' not in st.session_state:
        st.session_state.connections = []  # list of {src_id, src_port, tgt_id, tgt_port}
    if 'generated_code' not in st.session_state:
        st.session_state.generated_code = ''
    if 'status_msg' not in st.session_state:
        st.session_state.status_msg = '⬡ INGEN SYSTEMS :: CODEFORGE v2.0 NODAL — READY'
    if 'selected_block_id' not in st.session_state:
        st.session_state.selected_block_id = None
    if 'library_loaded' not in st.session_state:
        st.session_state.library_loaded = False

init_state()


# ───────────────────────────────────────────────────────────────────
#  LIBRARY LOADER
# ───────────────────────────────────────────────────────────────────
def load_default_library():
    """Try to load the bundled library.json"""
    lib_path = Path(__file__).parent / 'library.json'
    if lib_path.exists() and not st.session_state.library_loaded:
        with open(lib_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        st.session_state.library = data
        st.session_state.library_loaded = True
        n_fn = len(data.get('functions', []))
        n_var = len(data.get('variables', []))
        st.session_state.status_msg = f'✓  Library loaded: {n_fn} functions, {n_var} variables'

load_default_library()


# ───────────────────────────────────────────────────────────────────
#  DATAFLOW CODEGEN ENGINE (pure Python, no PyQt5)
# ───────────────────────────────────────────────────────────────────
def topo_sort_blocks(blocks, connections):
    """Kahn topological sort using flow connections."""
    ids = [b['block_id'] for b in blocks]
    adj = defaultdict(list)
    indeg = {bid: 0 for bid in ids}
    for c in connections:
        if c.get('type') == 'flow':
            src, tgt = c['src_id'], c['tgt_id']
            if src in indeg and tgt in indeg:
                adj[src].append(tgt)
                indeg[tgt] += 1
    queue = deque([bid for bid in ids if indeg[bid] == 0])
    ordered_ids = []
    while queue:
        bid = queue.popleft()
        ordered_ids.append(bid)
        for nb in adj[bid]:
            indeg[nb] -= 1
            if indeg[nb] == 0:
                queue.append(nb)
    # Remaining (cycles / disconnected)
    remaining = [bid for bid in ids if bid not in ordered_ids]
    ordered_ids += remaining
    block_map = {b['block_id']: b for b in blocks}
    return [block_map[bid] for bid in ordered_ids if bid in block_map]


def _get_data_sources(connections):
    """Map target (block_id, port_name) → source block_id for data connections."""
    src_map = {}
    for c in connections:
        if c.get('type') == 'data':
            src_map[(c['tgt_id'], c['tgt_port'])] = c['src_id']
    return src_map


def _resolve_var_value(src_id, blocks):
    """Get variable name/value from a source block."""
    for b in blocks:
        if b['block_id'] == src_id and b['block_type'] == 'variable':
            name = b['data'].get('name', 'var')
            lang = b['data'].get('language', 'PowerShell')
            if lang == 'PowerShell':
                return f"${name}"
            return name
    return None


def generate_code_ps(blocks, connections, program_name):
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ordered = topo_sort_blocks(blocks, connections)
    data_src = _get_data_sources(connections)

    lang_blocks = [b for b in ordered if b['data'].get('language', 'PowerShell') == 'PowerShell'
                   or b['block_type'] in ('control', 'variable')]
    fns   = [b for b in lang_blocks if b['block_type'] == 'function']
    vars_ = [b for b in lang_blocks if b['block_type'] == 'variable']
    ctrls = [b for b in lang_blocks if b['block_type'] == 'control']

    lines = [
        f"# ═══════════════════════════════════════════════════",
        f"# {program_name}.ps1  —  Generated by CODEFORGE v2.0",
        f"# INGEN Systems Workstation  /  {ts}",
        f"# ═══════════════════════════════════════════════════",
        "#Requires -Version 5.1",
        "Set-StrictMode -Version Latest",
        "$ErrorActionPreference = 'Stop'",
        "",
    ]
    if vars_:
        lines.append("# ─── Variables ───────────────────────────────────")
        for b in vars_:
            d = b['data']
            vn = f"${d.get('name', 'var')}"
            dv = d.get('default_value') or '$null'
            lines.append(f"{vn} = {dv}")
        lines.append("")
    if fns:
        lines.append("# ─── Functions ───────────────────────────────────")
        for b in fns:
            src = b['data'].get('source', '# [source not available]')
            lines += src.split('\n')
            lines.append("")
    lines.append("# ─── Main Execution ──────────────────────────────")
    lines.append(f'Write-Host "[INFO] Starting {program_name}" -ForegroundColor Green')
    lines.append("")
    for b in ordered:
        bt = b['block_type']
        bid = b['block_id']
        if bt == 'variable':
            continue
        elif bt == 'function':
            d = b['data']
            if d.get('language', 'PowerShell') != 'PowerShell':
                continue
            fname = d.get('name', 'Func')
            params_info = d.get('parameters', [])
            args = []
            for p in params_info:
                pname = p.get('name', '')
                key = (bid, pname)
                if key in data_src:
                    val = _resolve_var_value(data_src[key], blocks)
                    args.append(val or (p.get('default') or '$null'))
                else:
                    dv = p.get('default')
                    args.append(dv if dv is not None else ('$null' if p.get('required') else '$null'))
            if params_info:
                arg_str = ' '.join(f"-{p.get('name')} {a}" for p, a in zip(params_info, args))
            else:
                arg_str = ''
            lines.append(f"{fname} {arg_str}".strip())
        elif bt == 'control':
            emit_ctrl_ps(lines, b['data'])
    lines.append("")
    lines.append(f'Write-Host "[INFO] {program_name} completed." -ForegroundColor Green')
    return '\n'.join(lines)


def emit_ctrl_ps(lines, data, indent=0):
    pad = ' ' * indent
    struct = data.get('structure', '')
    if struct == 'if':
        cond = data.get('condition', '$true')
        lines += [f"{pad}if ({cond}) {{", f"{pad}    # TODO: if body", f"{pad}}}"]
    elif struct == 'for':
        var = data.get('var', 'i'); end = data.get('limit', '10')
        lines += [f"{pad}for (${var} = 0; ${var} -lt {end}; ${var}++) {{", f"{pad}    # TODO: loop body", f"{pad}}}"]
    elif struct == 'foreach':
        item = data.get('item', 'item'); coll = data.get('collection', '$collection')
        lines += [f"{pad}foreach (${item} in {coll}) {{", f"{pad}    # TODO: foreach body", f"{pad}}}"]
    elif struct == 'while':
        cond = data.get('condition', '$true')
        lines += [f"{pad}while ({cond}) {{", f"{pad}    # TODO: while body", f"{pad}}}"]
    elif struct == 'try_catch':
        lines += [f"{pad}try {{", f"{pad}    # TODO: try body",
                  f"{pad}}} catch {{", f"{pad}    Write-Error $_.Exception.Message", f"{pad}}}"]


def generate_code_cs(blocks, connections, program_name):
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ordered = topo_sort_blocks(blocks, connections)
    data_src = _get_data_sources(connections)

    fns   = [b for b in ordered if b['block_type'] == 'function' and b['data'].get('language') == 'CSharp']
    vars_ = [b for b in ordered if b['block_type'] == 'variable']
    ctrls = [b for b in ordered if b['block_type'] == 'control']

    ns = re.sub(r'[^a-zA-Z0-9_]', '_', program_name)
    lines = [
        f"// ═══════════════════════════════════════════════════",
        f"// {program_name}.cs  —  Generated by CODEFORGE v2.0",
        f"// INGEN Systems Workstation  /  {ts}",
        f"// ═══════════════════════════════════════════════════",
        "using System;",
        "using System.Collections.Generic;",
        "",
        f"namespace IngenSystems.{ns}",
        "{",
        f"    public static class {ns}",
        "    {",
    ]
    if vars_:
        lines.append("        // ─── Variables ─────────────────────────────")
        for b in vars_:
            d = b['data']
            vn = d.get('name', 'variable')
            dtype = d.get('datatype', 'string')
            dv = d.get('default_value') or 'null'
            cs_type = {'string': 'string', 'int': 'int', 'bool': 'bool',
                       'PSCredential': 'object', 'string[]': 'string[]'}.get(dtype, 'object')
            lines.append(f"        private static {cs_type} {vn} = {dv};")
        lines.append("")
    lines.append("        public static void Main(string[] args)")
    lines.append("        {")
    lines.append(f'            Console.WriteLine("[INFO] Starting {program_name}");')
    for b in ordered:
        bt = b['block_type']
        bid = b['block_id']
        if bt == 'variable':
            continue
        elif bt == 'function':
            d = b['data']
            if d.get('language') != 'CSharp':
                continue
            fname = d.get('name', 'Func')
            params_info = d.get('parameters', [])
            args = []
            for p in params_info:
                pname = p.get('name', '')
                key = (bid, pname)
                if key in data_src:
                    val = _resolve_var_value(data_src[key], blocks)
                    args.append(val or p.get('default', 'null'))
                else:
                    dv = p.get('default')
                    args.append(dv if dv is not None else 'null')
            arg_str = ', '.join(args)
            ret = d.get('returns', {})
            has_ret = isinstance(ret, dict) and ret.get('datatype', 'void') not in ('void', '')
            if has_ret:
                rtype = ret.get('datatype', 'object')
                lines.append(f"            var result_{bid[:4]} = {fname}({arg_str});")
            else:
                lines.append(f"            {fname}({arg_str});")
        elif bt == 'control':
            emit_ctrl_cs(lines, b['data'], indent=12)
    lines.append(f'            Console.WriteLine("[INFO] {program_name} completed.");')
    lines.append("        }")
    lines.append("")
    if fns:
        lines.append("        // ─── Functions ──────────────────────────────")
        for b in fns:
            src = b['data'].get('source', '// [source not available]')
            for line in src.split('\n'):
                lines.append(f"        {line}")
            lines.append("")
    lines.append("    }")
    lines.append("}")
    return '\n'.join(lines)


def emit_ctrl_cs(lines, data, indent=12):
    pad = ' ' * indent
    struct = data.get('structure', '')
    if struct == 'if':
        cond = data.get('condition', 'true')
        lines += [f"{pad}if ({cond})", f"{pad}{{", f"{pad}    // TODO", f"{pad}}}"]
    elif struct == 'for':
        var = data.get('var', 'i'); end = data.get('limit', '10')
        lines += [f"{pad}for (int {var} = 0; {var} < {end}; {var}++)", f"{pad}{{", f"{pad}    // TODO", f"{pad}}}"]
    elif struct == 'foreach':
        item = data.get('item', 'item'); coll = data.get('collection', 'collection')
        lines += [f"{pad}foreach (var {item} in {coll})", f"{pad}{{", f"{pad}    // TODO", f"{pad}}}"]
    elif struct == 'while':
        cond = data.get('condition', 'true')
        lines += [f"{pad}while ({cond})", f"{pad}{{", f"{pad}    // TODO", f"{pad}}}"]
    elif struct == 'try_catch':
        exc = data.get('exception', 'Exception')
        lines += [f"{pad}try", f"{pad}{{", f"{pad}    // TODO", f"{pad}}}",
                  f"{pad}catch ({exc} ex)", f"{pad}{{",
                  f'{pad}    Console.Error.WriteLine($"Error: {{ex.Message}}");', f"{pad}}}"]


def generate_code_js(blocks, connections, program_name):
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ordered = topo_sort_blocks(blocks, connections)
    data_src = _get_data_sources(connections)

    fns   = [b for b in ordered if b['block_type'] == 'function' and b['data'].get('language') == 'JavaScript']
    vars_ = [b for b in ordered if b['block_type'] == 'variable']

    fname_safe = re.sub(r'[^a-zA-Z0-9_]', '_', program_name)
    lines = [
        f"// ═══════════════════════════════════════════════════",
        f"// {program_name}.js  —  Generated by CODEFORGE v2.0",
        f"// INGEN Systems Workstation  /  {ts}",
        f"// ═══════════════════════════════════════════════════",
        "'use strict';",
        "",
    ]
    if vars_:
        lines.append("// ─── Variables ───────────────────────────────────")
        for b in vars_:
            d = b['data']
            kw = 'const' if d.get('scope') == 'global' else 'let'
            vn = d.get('name', 'variable')
            dv = d.get('default_value') or 'null'
            lines.append(f"{kw} {vn} = {dv};")
        lines.append("")
    if fns:
        lines.append("// ─── Functions ───────────────────────────────────")
        for b in fns:
            src = b['data'].get('source', '// [source not available]')
            lines += src.split('\n')
            lines.append("")
    lines.append("// ─── Main Execution ──────────────────────────────")
    lines.append(f"(async function {fname_safe}() {{")
    lines.append(f'  console.log("[INFO] Starting {program_name}");')
    for b in ordered:
        bt = b['block_type']
        bid = b['block_id']
        if bt == 'variable':
            continue
        elif bt == 'function':
            d = b['data']
            if d.get('language') != 'JavaScript':
                continue
            fname = d.get('name', 'func')
            params_info = d.get('parameters', [])
            args = []
            for p in params_info:
                pname = p.get('name', '')
                key = (bid, pname)
                if key in data_src:
                    val = _resolve_var_value(data_src[key], blocks)
                    args.append(val or p.get('default', 'null'))
                else:
                    dv = p.get('default')
                    args.append(dv if dv is not None else 'null')
            arg_str = ', '.join(args)
            ret = d.get('returns', {})
            has_ret = isinstance(ret, dict) and ret.get('datatype', 'void') not in ('void', '')
            if has_ret:
                lines.append(f"  const result_{bid[:4]} = await {fname}({arg_str});")
            else:
                lines.append(f"  await {fname}({arg_str});")
        elif bt == 'control':
            emit_ctrl_js(lines, b['data'], indent=2)
    lines.append(f'  console.log("[INFO] {program_name} completed.");')
    lines.append("})();")
    return '\n'.join(lines)


def emit_ctrl_js(lines, data, indent=2):
    pad = ' ' * indent
    struct = data.get('structure', '')
    if struct == 'if':
        cond = data.get('condition', 'true')
        lines += [f"{pad}if ({cond}) {{", f"{pad}  // TODO", f"{pad}}}"]
    elif struct == 'for':
        var = data.get('var', 'i'); end = data.get('limit', '10')
        lines += [f"{pad}for (let {var} = 0; {var} < {end}; {var}++) {{", f"{pad}  // TODO", f"{pad}}}"]
    elif struct == 'foreach':
        item = data.get('item', 'item'); coll = data.get('collection', 'collection')
        lines += [f"{pad}for (const {item} of {coll}) {{", f"{pad}  // TODO", f"{pad}}}"]
    elif struct == 'while':
        cond = data.get('condition', 'true')
        lines += [f"{pad}while ({cond}) {{", f"{pad}  // TODO", f"{pad}}}"]
    elif struct == 'try_catch':
        lines += [f"{pad}try {{", f"{pad}  // TODO", f"{pad}}} catch (err) {{",
                  f"{pad}  console.error('[ERROR]', err.message);", f"{pad}}}"]


def generate_code(blocks, connections, language, program_name):
    if not blocks:
        return f"# No blocks on canvas.\n# Add functions and variables from the library to get started."
    if language == 'PowerShell':
        return generate_code_ps(blocks, connections, program_name)
    elif language == 'CSharp':
        return generate_code_cs(blocks, connections, program_name)
    elif language == 'JavaScript':
        return generate_code_js(blocks, connections, program_name)
    return '# Unknown language'


# ───────────────────────────────────────────────────────────────────
#  HELPERS
# ───────────────────────────────────────────────────────────────────
def get_block_by_id(block_id):
    for b in st.session_state.canvas_blocks:
        if b['block_id'] == block_id:
            return b
    return None

def remove_block(block_id):
    st.session_state.canvas_blocks = [b for b in st.session_state.canvas_blocks if b['block_id'] != block_id]
    st.session_state.connections = [
        c for c in st.session_state.connections
        if c['src_id'] != block_id and c['tgt_id'] != block_id
    ]
    if st.session_state.selected_block_id == block_id:
        st.session_state.selected_block_id = None

def add_block(data, block_type):
    block = {
        'block_id': str(uuid.uuid4())[:8],
        'block_type': block_type,
        'data': data,
        'pos': len(st.session_state.canvas_blocks),
    }
    st.session_state.canvas_blocks.append(block)
    st.session_state.status_msg = f"✓  Added: {data.get('name', data.get('structure', '?'))}"
    return block

def add_connection(src_id, src_port, tgt_id, tgt_port, conn_type='flow'):
    # Avoid duplicates
    for c in st.session_state.connections:
        if c['src_id'] == src_id and c['tgt_id'] == tgt_id and c['src_port'] == src_port:
            return
    st.session_state.connections.append({
        'src_id': src_id, 'src_port': src_port,
        'tgt_id': tgt_id, 'tgt_port': tgt_port,
        'type': conn_type,
    })

def clear_canvas():
    st.session_state.canvas_blocks = []
    st.session_state.connections = []
    st.session_state.generated_code = ''
    st.session_state.selected_block_id = None
    st.session_state.status_msg = '⬡ Canvas cleared'

def auto_layout():
    """Reorder blocks list based on topo sort (visual reorder)."""
    if not st.session_state.canvas_blocks:
        return
    ordered = topo_sort_blocks(st.session_state.canvas_blocks, st.session_state.connections)
    for i, b in enumerate(ordered):
        b['pos'] = i
    st.session_state.canvas_blocks = ordered
    st.session_state.status_msg = '✓  Auto-layout applied'

def get_families(items):
    fams = sorted(set(i.get('famille', 'Other') for i in items if i.get('famille')))
    return fams

LANG_COLORS = {
    'PowerShell': '#ffb000',
    'CSharp':     '#00e5ff',
    'JavaScript': '#80ff9f',
    'Python':     '#ff00aa',
}
LANG_EXTS = {
    'PowerShell': 'ps1',
    'CSharp': 'cs',
    'JavaScript': 'js',
}


# ───────────────────────────────────────────────────────────────────
#  EXPORT PROJECT
# ───────────────────────────────────────────────────────────────────
def export_project(program_name, language):
    code = generate_code(
        st.session_state.canvas_blocks,
        st.session_state.connections,
        language, program_name
    )
    return json.dumps({
        'codeforge_version': '2.0',
        'saved_at': datetime.now().isoformat(),
        'library': st.session_state.library,
        'canvas': {
            'blocks': st.session_state.canvas_blocks,
            'connections': st.session_state.connections,
        },
        'output': {
            'language': language,
            'name': program_name,
            'code': code,
        }
    }, indent=2, ensure_ascii=False)


def import_project(proj_data):
    if 'library' in proj_data:
        st.session_state.library = proj_data['library']
    if 'canvas' in proj_data:
        canvas = proj_data['canvas']
        st.session_state.canvas_blocks = canvas.get('blocks', [])
        st.session_state.connections = canvas.get('connections', [])
    st.session_state.status_msg = '✓  Project loaded'


# ───────────────────────────────────────────────────────────────────
#  HEADER
# ───────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="forge-header">
    <h1>⚙ CODEFORGE v2.0 — INGEN SYSTEMS WORKSTATION</h1>
    <small>VISUAL PROGRAM COMPOSER · NODE-BASED CODEGEN ENGINE · {datetime.now().strftime('%Y-%m-%d %H:%M')}</small>
</div>
""", unsafe_allow_html=True)


# ───────────────────────────────────────────────────────────────────
#  SIDEBAR — LIBRARY EXPLORER
# ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-header">▸ ELEMENT LIBRARY</div>', unsafe_allow_html=True)

    # Library file uploader
    with st.expander("⊞ LOAD LIBRARY JSON", expanded=False):
        uploaded = st.file_uploader("Upload library.json", type=['json'], key='lib_upload', label_visibility='collapsed')
        if uploaded:
            data = json.load(uploaded)
            st.session_state.library = data
            n_fn = len(data.get('functions', []))
            n_var = len(data.get('variables', []))
            st.session_state.status_msg = f'✓  Library loaded: {n_fn} functions, {n_var} variables'
            st.session_state.library_loaded = True
            st.rerun()

    lib = st.session_state.library
    n_fn  = len(lib.get('functions', []))
    n_var = len(lib.get('variables', []))
    st.markdown(f'<small style="color:var(--white-dim);">📦 {n_fn} functions · {n_var} variables</small>', unsafe_allow_html=True)

    search_q = st.text_input("🔍", placeholder="/ search elements...", label_visibility='collapsed', key='lib_search')
    lang_filter = st.selectbox("Language", ['ALL', 'PowerShell', 'CSharp', 'JavaScript', 'Python'],
                                label_visibility='collapsed', key='lib_lang')

    functions = lib.get('functions', [])
    variables = lib.get('variables', [])

    # Filter
    def matches(item):
        lf = lang_filter
        sq = search_q.lower()
        if lf != 'ALL' and item.get('language', '') != lf:
            return False
        if sq and sq not in item.get('name', '').lower() and sq not in item.get('famille', '').lower():
            return False
        return True

    fns_filtered  = [f for f in functions if matches(f)]
    vars_filtered = [v for v in variables if matches(v)]

    # ─ FUNCTIONS ─
    if fns_filtered:
        st.markdown('<div class="section-header" style="font-size:0.7rem;">⚙ FUNCTIONS</div>', unsafe_allow_html=True)
        fam_groups = defaultdict(list)
        for fn in fns_filtered:
            fam_groups[fn.get('famille', 'Other')].append(fn)

        for fam, fns_in_fam in sorted(fam_groups.items()):
            with st.expander(f"📂 {fam} ({len(fns_in_fam)})", expanded=False):
                for fn in fns_in_fam:
                    lang = fn.get('language', '')
                    lc = LANG_COLORS.get(lang, '#00ff41')
                    col1, col2 = st.columns([4, 1])
                    with col1:
                        st.markdown(
                            f'<div class="node-fn">'
                            f'<div class="name">{fn["name"]}</div>'
                            f'<div class="meta" style="color:{lc};">{lang}</div>'
                            f'<div class="meta">{fn.get("description", "")[:60]}</div>'
                            f'</div>',
                            unsafe_allow_html=True
                        )
                    with col2:
                        if st.button("⊕", key=f"add_fn_{fn['id']}", help=f"Add {fn['name']} to canvas"):
                            add_block(fn, 'function')
                            st.rerun()

    # ─ VARIABLES ─
    if vars_filtered:
        st.markdown('<div class="section-header" style="font-size:0.7rem; margin-top:0.5rem;">◈ VARIABLES</div>', unsafe_allow_html=True)
        for var in vars_filtered:
            col1, col2 = st.columns([4, 1])
            with col1:
                lang = var.get('language', '')
                lc = LANG_COLORS.get(lang, '#ffb000')
                st.markdown(
                    f'<div class="node-var">'
                    f'<div class="name">{var["name"]}</div>'
                    f'<div class="meta" style="color:{lc};">{var.get("datatype","")} · {lang}</div>'
                    f'<div class="meta">{var.get("description","")[:50]}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
            with col2:
                if st.button("⊕", key=f"add_var_{var['id']}", help=f"Add ${var['name']}"):
                    add_block(var, 'variable')
                    st.rerun()

    if not fns_filtered and not vars_filtered:
        st.markdown('<small style="color:var(--white-dim);">No elements match the filter.</small>', unsafe_allow_html=True)


# ───────────────────────────────────────────────────────────────────
#  MAIN AREA — 3 columns: canvas | connections | properties+output
# ───────────────────────────────────────────────────────────────────
col_canvas, col_conn, col_right = st.columns([5, 2, 4], gap="small")

# ─────────────────────────── CANVAS ────────────────────────────────
with col_canvas:
    st.markdown('<div class="section-header">▸ CANVAS</div>', unsafe_allow_html=True)

    # Toolbar
    tc1, tc2, tc3, tc4, tc5 = st.columns(5)
    with tc1:
        if st.button("⚡ GENERATE", help="Generate code from graph"):
            lang = st.session_state.get('output_lang', 'PowerShell')
            name = st.session_state.get('output_name', 'GeneratedProgram')
            code = generate_code(st.session_state.canvas_blocks,
                                 st.session_state.connections, lang, name)
            st.session_state.generated_code = code
            st.session_state.status_msg = f'✓  Code generated ({lang}) — {len(code.splitlines())} lines'
            st.rerun()
    with tc2:
        if st.button("⊞ AUTO-LAYOUT", help="Topological sort layout"):
            auto_layout()
            st.rerun()
    with tc3:
        if st.button("⊕ CTRL", help="Add control structure"):
            st.session_state['show_ctrl_dialog'] = True
    with tc4:
        if st.button("🗑 CLEAR", help="Clear canvas"):
            clear_canvas()
            st.rerun()
    with tc5:
        n_blocks = len(st.session_state.canvas_blocks)
        st.markdown(f'<div style="color:var(--white-dim);font-size:0.7rem;padding-top:0.6rem;">BLOCKS: {n_blocks}</div>',
                    unsafe_allow_html=True)

    # Control structure dialog (inline)
    if st.session_state.get('show_ctrl_dialog'):
        with st.expander("⬡ ADD CONTROL STRUCTURE", expanded=True):
            struct_type = st.selectbox("Structure", ['if', 'for', 'foreach', 'while', 'try_catch'], key='ctrl_struct')
            ctrl_data = {'type': 'control', 'structure': struct_type,
                         'name': struct_type.upper(), 'language': 'ALL'}
            if struct_type == 'if':
                ctrl_data['condition'] = st.text_input("Condition", "$true", key='ctrl_cond')
            elif struct_type == 'for':
                ctrl_data['var'] = st.text_input("Variable", "i", key='ctrl_var')
                ctrl_data['limit'] = st.text_input("Limit", "10", key='ctrl_limit')
            elif struct_type == 'foreach':
                ctrl_data['item'] = st.text_input("Item var", "item", key='ctrl_item')
                ctrl_data['collection'] = st.text_input("Collection", "$collection", key='ctrl_coll')
            elif struct_type == 'while':
                ctrl_data['condition'] = st.text_input("Condition", "$true", key='ctrl_while_cond')
            c1, c2 = st.columns(2)
            with c1:
                if st.button("✓ ADD", key='ctrl_add_btn'):
                    add_block(ctrl_data, 'control')
                    st.session_state['show_ctrl_dialog'] = False
                    st.rerun()
            with c2:
                if st.button("✕ CANCEL", key='ctrl_cancel_btn'):
                    st.session_state['show_ctrl_dialog'] = False
                    st.rerun()

    # ─ CANVAS BLOCKS ─
    blocks = st.session_state.canvas_blocks
    if not blocks:
        st.markdown("""
<div style="border:1px dashed var(--border-b);padding:2rem;text-align:center;color:var(--white-dim);margin-top:0.5rem;">
    <div style="font-size:1.5rem;color:var(--green-dim);">⬡</div>
    <div style="font-size:0.75rem;margin-top:0.5rem;">CANVAS EMPTY</div>
    <div style="font-size:0.65rem;margin-top:0.3rem;">Add elements from the library panel →</div>
</div>""", unsafe_allow_html=True)
    else:
        for b in blocks:
            bid   = b['block_id']
            bt    = b['block_type']
            d     = b['data']
            name  = d.get('name', d.get('structure', '?'))
            lang  = d.get('language', '')
            fam   = d.get('famille', '')
            lc    = LANG_COLORS.get(lang, '#00ff41')
            is_sel = (bid == st.session_state.selected_block_id)

            css_class = {
                'function': 'canvas-block-fn',
                'variable': 'canvas-block-var',
                'control':  'canvas-block-ctrl',
            }.get(bt, 'canvas-block-fn')

            sel_style = 'box-shadow:0 0 12px var(--green-dim);' if is_sel else ''

            col_blk, col_act = st.columns([8, 2])
            with col_blk:
                icon = {'function': '⚙', 'variable': '◈', 'control': '⬡'}.get(bt, '□')
                badge_color = {'function': 'var(--fn-col)', 'variable': 'var(--var-col)', 'control': 'var(--ctrl-col)'}.get(bt, 'var(--green)')

                if bt == 'function':
                    ret = d.get('returns', {})
                    ret_info = f"→ {ret.get('datatype','')}" if isinstance(ret, dict) and ret.get('datatype','void') != 'void' else ''
                    params = d.get('parameters', [])
                    np = len(params)
                    extra = f'<div class="canvas-block-sub" style="color:{lc};">{lang} · {fam} · {np} param(s) {ret_info}</div>'
                elif bt == 'variable':
                    dtype = d.get('datatype', '')
                    dv = d.get('default_value', '')
                    extra = f'<div class="canvas-block-sub" style="color:{lc};">{dtype} = {str(dv)[:30]}</div>'
                else:
                    struct = d.get('structure', '')
                    extra = f'<div class="canvas-block-sub" style="color:var(--ctrl-col);">CONTROL · {struct.upper()}</div>'

                # Flow ports visual
                params_list = d.get('parameters', [])
                port_html = ''
                if bt == 'function':
                    in_ports = ' '.join(f'<span class="port-data">⬤ {p["name"]}</span>' for p in params_list[:3])
                    if len(params_list) > 3:
                        in_ports += f' <span style="color:var(--white-dim);font-size:0.65rem;">+{len(params_list)-3}</span>'
                    port_html = f'<div style="margin-top:4px;font-size:0.65rem;">{in_ports}</div>'

                sel_outline = f'outline:1px solid {badge_color};' if is_sel else ''
                st.markdown(
                    f'<div class="{css_class}" style="{sel_style}{sel_outline}">'
                    f'<span style="color:{badge_color};font-size:0.75rem;">{icon}</span> '
                    f'<span class="canvas-block-title" style="color:{badge_color};">{name}</span>'
                    f' <span style="background:{badge_color}22;color:{badge_color};border:1px solid {badge_color}44;'
                    f'padding:0 3px;font-size:0.6rem;">{bt.upper()}</span>'
                    f'{extra}{port_html}'
                    f'</div>',
                    unsafe_allow_html=True
                )
                # Select on click via button (invisible-ish)
                if st.button(f"SELECT", key=f"sel_{bid}", help="Inspect this block"):
                    st.session_state.selected_block_id = bid
                    st.rerun()

            with col_act:
                if st.button("✕", key=f"del_{bid}", help="Remove block"):
                    remove_block(bid)
                    st.rerun()

                # Move up/down
                idx = next((i for i, x in enumerate(blocks) if x['block_id'] == bid), None)
                c_up, c_dn = st.columns(2)
                with c_up:
                    if idx is not None and idx > 0:
                        if st.button("↑", key=f"up_{bid}"):
                            blocks[idx], blocks[idx-1] = blocks[idx-1], blocks[idx]
                            st.rerun()
                with c_dn:
                    if idx is not None and idx < len(blocks) - 1:
                        if st.button("↓", key=f"dn_{bid}"):
                            blocks[idx], blocks[idx+1] = blocks[idx+1], blocks[idx]
                            st.rerun()


# ─────────────────────────── CONNECTIONS ────────────────────────────
with col_conn:
    st.markdown('<div class="section-header">▸ CONNECTIONS</div>', unsafe_allow_html=True)

    blocks = st.session_state.canvas_blocks
    connections = st.session_state.connections

    if len(blocks) >= 2:
        block_names = {b['block_id']: b['data'].get('name', b['data'].get('structure', b['block_id'])) for b in blocks}

        with st.expander("⊕ ADD FLOW CONNECTION", expanded=True):
            src_options = {f"{block_names[b['block_id']]} [{b['block_id'][:4]}]": b['block_id'] for b in blocks}
            tgt_options = {f"{block_names[b['block_id']]} [{b['block_id'][:4]}]": b['block_id'] for b in blocks}

            src_label = st.selectbox("FROM (flow_out)", list(src_options.keys()), key='conn_src')
            tgt_label = st.selectbox("TO (flow_in)",    list(tgt_options.keys()), key='conn_tgt')
            if st.button("⟶ CONNECT FLOW"):
                src_id = src_options[src_label]
                tgt_id = tgt_options[tgt_label]
                if src_id != tgt_id:
                    add_connection(src_id, 'flow_out', tgt_id, 'flow_in', 'flow')
                    st.session_state.status_msg = f'✓  Flow connected: {block_names[src_id]} → {block_names[tgt_id]}'
                    st.rerun()

        with st.expander("⊕ ADD DATA CONNECTION", expanded=False):
            # Data: variable → function parameter
            vars_on_canvas = [b for b in blocks if b['block_type'] == 'variable']
            fns_on_canvas  = [b for b in blocks if b['block_type'] == 'function']
            if vars_on_canvas and fns_on_canvas:
                var_opts = {f"${b['data']['name']} [{b['block_id'][:4]}]": b['block_id'] for b in vars_on_canvas}
                fn_opts  = {f"{b['data']['name']} [{b['block_id'][:4]}]": b['block_id'] for b in fns_on_canvas}
                sel_var = st.selectbox("Variable (source)", list(var_opts.keys()), key='data_var')
                sel_fn  = st.selectbox("Function (target)", list(fn_opts.keys()),  key='data_fn')
                fn_id = fn_opts[sel_fn]
                fn_block = next(b for b in fns_on_canvas if b['block_id'] == fn_id)
                params = fn_block['data'].get('parameters', [])
                if params:
                    param_opts = [p['name'] for p in params]
                    sel_param = st.selectbox("Parameter", param_opts, key='data_param')
                    if st.button("⟶ CONNECT DATA"):
                        var_id = var_opts[sel_var]
                        add_connection(var_id, 'value_out', fn_id, sel_param, 'data')
                        st.session_state.status_msg = '✓  Data connection added'
                        st.rerun()
                else:
                    st.markdown('<small style="color:var(--white-dim);">No parameters on this function.</small>', unsafe_allow_html=True)
            else:
                st.markdown('<small style="color:var(--white-dim);">Need ≥1 variable and ≥1 function on canvas.</small>', unsafe_allow_html=True)
    else:
        st.markdown('<small style="color:var(--white-dim);">Add ≥2 blocks to create connections.</small>', unsafe_allow_html=True)

    # Show current connections
    st.markdown('<div class="section-header" style="margin-top:0.6rem;">ACTIVE CONNECTIONS</div>', unsafe_allow_html=True)
    if connections:
        block_names_map = {b['block_id']: b['data'].get('name', b['data'].get('structure', b['block_id'])) for b in blocks}
        for i, c in enumerate(connections):
            src_name = block_names_map.get(c['src_id'], c['src_id'][:4])
            tgt_name = block_names_map.get(c['tgt_id'], c['tgt_id'][:4])
            ctype = c.get('type', 'flow')
            col_c, col_del = st.columns([5, 1])
            with col_c:
                if ctype == 'flow':
                    st.markdown(f'<div style="font-size:0.72rem;color:var(--flow);">▶ {src_name} → {tgt_name}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div style="font-size:0.72rem;color:var(--cyan);">⬤ {src_name}.out → {tgt_name}.{c.get("tgt_port","?")}</div>', unsafe_allow_html=True)
            with col_del:
                if st.button("✕", key=f"delconn_{i}"):
                    st.session_state.connections.pop(i)
                    st.rerun()
    else:
        st.markdown('<small style="color:var(--white-dim);">No connections yet.</small>', unsafe_allow_html=True)


# ────────────────── RIGHT PANEL: PROPERTIES + OUTPUT ───────────────
with col_right:
    tabs = st.tabs(["⚡ CODE GEN", "▸ PROPERTIES", "📁 PROJECT"])

    # ─ CODE GEN TAB ─
    with tabs[0]:
        st.markdown('<div class="section-header">▸ CODE GENERATION</div>', unsafe_allow_html=True)
        col_l, col_n = st.columns(2)
        with col_l:
            output_lang = st.selectbox("Language", ['PowerShell', 'CSharp', 'JavaScript'],
                                        key='output_lang', label_visibility='visible')
        with col_n:
            output_name = st.text_input("Program name", value='GeneratedProgram',
                                         key='output_name', label_visibility='visible')

        if st.button("⚡ GENERATE CODE", key='gen_btn_right'):
            code = generate_code(st.session_state.canvas_blocks,
                                 st.session_state.connections,
                                 output_lang, output_name)
            st.session_state.generated_code = code
            st.session_state.status_msg = f'✓  Code generated ({output_lang}) — {len(code.splitlines())} lines'

        code = st.session_state.generated_code
        if code:
            ext = LANG_EXTS.get(output_lang, 'txt')
            lang_map = {'PowerShell': 'powershell', 'CSharp': 'csharp', 'JavaScript': 'javascript'}
            st.code(code, language=lang_map.get(output_lang, 'text'))

            st.download_button(
                label=f"↓ DOWNLOAD .{ext}",
                data=code.encode('utf-8'),
                file_name=f"{output_name}.{ext}",
                mime='text/plain',
            )
        else:
            st.markdown('<small style="color:var(--white-dim);">Generate code to see the output here.</small>', unsafe_allow_html=True)

    # ─ PROPERTIES TAB ─
    with tabs[1]:
        st.markdown('<div class="section-header">▸ BLOCK INSPECTOR</div>', unsafe_allow_html=True)
        sel_id = st.session_state.selected_block_id
        if sel_id:
            block = get_block_by_id(sel_id)
            if block:
                d = block['data']
                bt = block['block_type']
                name = d.get('name', d.get('structure', '?'))
                lang = d.get('language', '')
                lc = LANG_COLORS.get(lang, '#00ff41')

                st.markdown(f"""
<div style="background:var(--bg-card);border:1px solid var(--border-b);padding:0.6rem;margin-bottom:0.5rem;">
    <div style="color:{lc};font-weight:bold;font-size:0.9rem;">{name}</div>
    <div style="color:var(--white-dim);font-size:0.7rem;">ID: {sel_id} · TYPE: {bt.upper()} · LANG: {lang}</div>
    <div style="color:var(--amber);font-size:0.75rem;margin-top:4px;">{d.get('famille','')}</div>
    <div style="color:var(--white);font-size:0.72rem;margin-top:4px;">{d.get('description','')}</div>
</div>""", unsafe_allow_html=True)

                if bt == 'function':
                    params = d.get('parameters', [])
                    if params:
                        st.markdown('<div style="color:var(--amber);font-size:0.75rem;">PARAMETERS:</div>', unsafe_allow_html=True)
                        for p in params:
                            req_icon = '✓' if p.get('required') else '○'
                            dv = f" = {p.get('default', '')}" if not p.get('required') and p.get('default') else ''
                            st.markdown(
                                f'<div style="font-size:0.72rem;padding:2px 0;">'
                                f'<span style="color:var(--green);">{req_icon}</span> '
                                f'<span style="color:var(--cyan);">{p.get("name","")}</span> : '
                                f'<span style="color:var(--amber);">{p.get("datatype","")}</span>'
                                f'<span style="color:var(--white-dim);">{dv}</span>'
                                f'</div>',
                                unsafe_allow_html=True
                            )
                    ret = d.get('returns', {})
                    if isinstance(ret, dict) and ret.get('datatype', 'void') != 'void':
                        st.markdown(f'<div style="font-size:0.72rem;color:var(--amber-dim);margin-top:4px;">RETURNS: <span style="color:var(--amber);">{ret.get("datatype","")}</span></div>', unsafe_allow_html=True)
                    tags = d.get('tags', [])
                    if tags:
                        chips = ' '.join(f'<span class="tag-chip">{t}</span>' for t in tags)
                        st.markdown(f'<div style="margin-top:6px;">{chips}</div>', unsafe_allow_html=True)

                    # Source code
                    if d.get('source'):
                        with st.expander("SOURCE CODE", expanded=False):
                            lm = {'PowerShell': 'powershell', 'CSharp': 'csharp', 'JavaScript': 'javascript'}
                            st.code(d['source'], language=lm.get(lang, 'text'))

                elif bt == 'variable':
                    st.markdown(f"""
<div style="font-size:0.75rem;">
    <div>DATATYPE: <span style="color:var(--amber);">{d.get("datatype","")}</span></div>
    <div>SCOPE: <span style="color:var(--cyan);">{d.get("scope","")}</span></div>
    <div>DEFAULT: <span style="color:var(--green);">{d.get("default_value","")}</span></div>
</div>""", unsafe_allow_html=True)

                elif bt == 'control':
                    struct = d.get('structure', '')
                    st.markdown(f'<div style="font-size:0.75rem;color:var(--ctrl-col);">STRUCTURE: {struct.upper()}</div>', unsafe_allow_html=True)
                    for k, v in d.items():
                        if k not in ('type', 'structure', 'name', 'description', 'language'):
                            st.markdown(f'<div style="font-size:0.72rem;">{k}: <span style="color:var(--amber);">{v}</span></div>', unsafe_allow_html=True)
        else:
            st.markdown('<small style="color:var(--white-dim);">Select a block on the canvas to inspect.</small>', unsafe_allow_html=True)

    # ─ PROJECT TAB ─
    with tabs[2]:
        st.markdown('<div class="section-header">▸ PROJECT I/O</div>', unsafe_allow_html=True)

        # Export
        st.markdown('<div style="color:var(--amber);font-size:0.75rem;">EXPORT PROJECT (.cfproj)</div>', unsafe_allow_html=True)
        proj_json = export_project(
            st.session_state.get('output_name', 'GeneratedProgram'),
            st.session_state.get('output_lang', 'PowerShell')
        )
        st.download_button(
            label="↓ DOWNLOAD .cfproj",
            data=proj_json.encode('utf-8'),
            file_name=f"{st.session_state.get('output_name','project')}.cfproj",
            mime='application/json',
        )

        st.markdown('<hr>', unsafe_allow_html=True)

        # Import
        st.markdown('<div style="color:var(--amber);font-size:0.75rem;">IMPORT PROJECT (.cfproj)</div>', unsafe_allow_html=True)
        proj_file = st.file_uploader("Upload .cfproj", type=['cfproj', 'json'], key='proj_upload', label_visibility='collapsed')
        if proj_file:
            proj_data = json.load(proj_file)
            if st.button("⊞ LOAD PROJECT"):
                import_project(proj_data)
                st.rerun()

        st.markdown('<hr>', unsafe_allow_html=True)

        # Stats
        st.markdown('<div style="color:var(--amber);font-size:0.75rem;">CANVAS STATS</div>', unsafe_allow_html=True)
        blocks = st.session_state.canvas_blocks
        fn_count  = sum(1 for b in blocks if b['block_type'] == 'function')
        var_count = sum(1 for b in blocks if b['block_type'] == 'variable')
        ctrl_count = sum(1 for b in blocks if b['block_type'] == 'control')
        conn_count = len(st.session_state.connections)
        m1, m2 = st.columns(2)
        with m1:
            st.metric("Functions", fn_count)
            st.metric("Variables", var_count)
        with m2:
            st.metric("Controls", ctrl_count)
            st.metric("Connections", conn_count)


# ───────────────────────────────────────────────────────────────────
#  STATUS BAR
# ───────────────────────────────────────────────────────────────────
st.markdown(
    f'<div class="status-bar">⬡ {st.session_state.status_msg} &nbsp;|&nbsp; '
    f'BLOCKS: {len(st.session_state.canvas_blocks)} &nbsp;|&nbsp; '
    f'CONNS: {len(st.session_state.connections)} &nbsp;|&nbsp; '
    f'{datetime.now().strftime("%H:%M:%S")}'
    f'</div>',
    unsafe_allow_html=True
)
