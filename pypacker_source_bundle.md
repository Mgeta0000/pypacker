# Python Project Source Bundle

> Python ASTを用いた静的解析です。コードの実行はしていません。
> 依存関係はimportからの推定です。呼び出し関係は静的に解決可能な範囲で表示します。

## 概要

- 生成日時: 2027-01-01T16:02:16+09:00
- ルートフォルダ: `pypacker`
- 収録Pythonファイル数: 2
- 収録ソース文字数: 42,899

## ファイル一覧

- `packer_v4_1_analysis.py`
- `pypacker_v4_1.py`

## ファイル間の依存関係（importに基づく推定）

### `packer_v4_1_analysis.py`
- プロジェクト内の依存先は検出されませんでした。

### `pypacker_v4_1.py`
- → `packer_v4_1_analysis.py`  L5: `from packer_v4_1_analysis import analyze_project, render_analysis`

## クラス・関数・import一覧

### `packer_v4_1_analysis.py`
**定義**
- L10: `def text(node)`
- L18: `class FunctionInfo()`
- L32: `class CallInfo()`
- L45: `class ProjectAnalysis()`
- L51: `class Outline()`
- L52: `def __init__(self)  [Outline.__init__]`
- L57: `def add(self, node, depth, label)  [Outline.add]`
- L60: `def block(self, statements, depth=0, conditional=False)  [Outline.block]`
- L110: `class Calls(ast.NodeVisitor)`
- L111: `def __init__(self)  [Calls.__init__]`
- L113: `def visit_Call(self, node)  [Calls.visit_Call]`
- L116: `def visit_FunctionDef(self, node)  [Calls.visit_FunctionDef]`
- L119: `def visit_ClassDef(self, node)  [Calls.visit_ClassDef]`
- L121: `def visit_Lambda(self, node)  [Calls.visit_Lambda]`
- L125: `def analyze_project(root, selected)`
- L158: `def collect(nodes, scope='')  [analyze_project.collect]`
- L255: `def render_analysis(result, sections, files=None)`
- L267: `def grouped(items, key)  [render_analysis.grouped]`
- L272: `def noteworthy(c)  [render_analysis.noteworthy]`
**import**
- L2: `import ast`
- L3: `import builtins`
- L4: `import tokenize`
- L5: `from collections import defaultdict`
- L6: `from dataclasses import dataclass, field`
- L7: `from pathlib import Path`
- L257: `from collections import Counter`

### `pypacker_v4_1.py`
**定義**
- L27: `def discover(folder)`
- L37: `def name_for(path, root)`
- L47: `def unparse(node)`
- L54: `def function_signature(node)`
- L81: `class DefinitionVisitor(ast.NodeVisitor)`
- L82: `def __init__(self)  [DefinitionVisitor.__init__]`
- L86: `def visit_ClassDef(self, node)  [DefinitionVisitor.visit_ClassDef]`
- L93: `def visit_FunctionDef(self, node)  [DefinitionVisitor.visit_FunctionDef]`
- L96: `def visit_AsyncFunctionDef(self, node)  [DefinitionVisitor.visit_AsyncFunctionDef]`
- L99: `def function(self, node)  [DefinitionVisitor.function]`
- L107: `def analyze(path)`
- L133: `def dependencies(info, root, aliases)`
- L170: `def build_aliases(root, known, inspected)`
- L191: `def estimate_tokens(text)`
- L196: `def plan_parts(root, selected, known, budget=16000, sections=None)`
- L243: `def export_structured(root, selected, known, sections, dest, budget)`
- L275: `def make_markdown(root, selected, known, sections=None)`
- L339: `class Application(tk.Tk)`
- L340: `def __init__(self)  [Application.__init__]`
- L354: `def build(self)  [Application.build]`
- L403: `def choose_folder(self)  [Application.choose_folder]`
- L409: `def choose_files(self)  [Application.choose_files]`
- L422: `def load(self, root, files)  [Application.load]`
- L460: `def descendant_files(self, iid)  [Application.descendant_files]`
- L468: `def redraw(self)  [Application.redraw]`
- L481: `def toggle(self, iid)  [Application.toggle]`
- L488: `def on_click(self, event)  [Application.on_click]`
- L498: `def on_space(self, _event)  [Application.on_space]`
- L509: `def set_all(self, flag)  [Application.set_all]`
- L514: `def refresh_status(self)  [Application.refresh_status]`
- L519: `def selected_and_budget(self)  [Application.selected_and_budget]`
- L536: `def preview_split(self)  [Application.preview_split]`
- L551: `def export_split(self)  [Application.export_split]`
- L572: `def export(self)  [Application.export]`
**import**
- L4: `import ast`
- L5: `from packer_v4_1_analysis import analyze_project, render_analysis`
- L6: `import os`
- L7: `import re`
- L8: `import tokenize`
- L9: `from collections import defaultdict`
- L10: `from datetime import datetime`
- L11: `from pathlib import Path`
- L12: `import tkinter as tk`
- L13: `from tkinter import ttk, filedialog, messagebox`

## Call Graph

> 通常表示はプロジェクト内で解決できた呼び出しのみ。実行順序は保証しません。

### `packer_v4_1_analysis.py::Outline.block`
- L63:16 [2] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L66:16 [4] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L66:46 [5] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L67:16 [6] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L69:20 [7] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L70:20 [8] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L72:37 [10] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L72:98 [12] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L72:127 [13] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L73:16 [14] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L74:16 [15] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L76:20 [16] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L77:20 [17] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L79:16 [19] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L79:58 [21] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L80:16 [22] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L82:16 [24] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L82:49 [25] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L84:69 [27] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L84:101 [28] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L85:20 [29] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L87:16 [31] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L88:16 [32] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L90:20 [33] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L90:58 [34] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L91:20 [35] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L93:20 [36] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L95:20 [37] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L96:20 [38] `self.block()` → `packer_v4_1_analysis.py::Outline.block` (resolved)
- L98:16 [39] `self.add()` → `packer_v4_1_analysis.py::Outline.add` (resolved)
- L98:38 [40] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L100:39 [43] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L100:107 [45] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L103:56 [48] `text()` → `packer_v4_1_analysis.py::text` (resolved)
- L105:28 [50] `text()` → `packer_v4_1_analysis.py::text` (resolved)

### `packer_v4_1_analysis.py::analyze_project`
- L186:19 [40] `text()` → `packer_v4_1_analysis.py::text` (resolved)

### `pypacker_v4_1.py::function_signature`
- L60:33 [5] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L62:26 [6] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L67:53 [11] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L71:33 [14] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L73:26 [15] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L76:53 [18] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)
- L78:62 [21] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)

### `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`
- L88:74 [4] `unparse()` → `pypacker_v4_1.py::unparse` (resolved)

### `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`
- L94:8 [1] `self.function()` → `pypacker_v4_1.py::DefinitionVisitor.function` (resolved)

### `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`
- L97:8 [1] `self.function()` → `pypacker_v4_1.py::DefinitionVisitor.function` (resolved)

### `pypacker_v4_1.py::DefinitionVisitor.function`
- L101:40 [3] `function_signature()` → `pypacker_v4_1.py::function_signature` (resolved)

### `pypacker_v4_1.py::build_aliases`
- L175:20 [3] `name_for()` → `pypacker_v4_1.py::name_for` (resolved)

### `pypacker_v4_1.py::plan_parts`
- L200:13 [5] `analyze()` → `pypacker_v4_1.py::analyze` (resolved)
- L201:12 [6] `build_aliases()` → `pypacker_v4_1.py::build_aliases` (resolved)
- L202:28 [8] `dependencies()` → `pypacker_v4_1.py::dependencies` (resolved)
- L203:24 [10] `estimate_tokens()` → `pypacker_v4_1.py::estimate_tokens` (resolved)
- L206:19 [12] `analyze_project()` → `packer_v4_1_analysis.py::analyze_project` (resolved)
- L209:27 [15] `estimate_tokens()` → `pypacker_v4_1.py::estimate_tokens` (resolved)
- L209:43 [16] `render_analysis()` → `packer_v4_1_analysis.py::render_analysis` (resolved)

### `pypacker_v4_1.py::export_structured`
- L248:12 [3] `plan_parts()` → `pypacker_v4_1.py::plan_parts` (resolved)
- L252:17 [5] `make_markdown()` → `pypacker_v4_1.py::make_markdown` (resolved)
- L264:25 [12] `make_markdown()` → `pypacker_v4_1.py::make_markdown` (resolved)

### `pypacker_v4_1.py::make_markdown`
- L285:15 [15] `analyze()` → `pypacker_v4_1.py::analyze` (resolved)
- L301:18 [26] `build_aliases()` → `pypacker_v4_1.py::build_aliases` (resolved)
- L305:19 [29] `dependencies()` → `pypacker_v4_1.py::dependencies` (resolved)
- L326:18 [45] `analyze_project()` → `packer_v4_1_analysis.py::analyze_project` (resolved)
- L327:19 [47] `render_analysis()` → `packer_v4_1_analysis.py::render_analysis` (resolved)

### `pypacker_v4_1.py::Application.__init__`
- L352:8 [8] `self.build()` → `pypacker_v4_1.py::Application.build` (resolved)

### `pypacker_v4_1.py::Application.choose_folder`
- L407:12 [4] `self.load()` → `pypacker_v4_1.py::Application.load` (resolved)
- L407:28 [5] `discover()` → `pypacker_v4_1.py::discover` (resolved)

### `pypacker_v4_1.py::Application.choose_files`
- L420:8 [8] `self.load()` → `pypacker_v4_1.py::Application.load` (resolved)

### `pypacker_v4_1.py::Application.load`
- L458:8 [25] `self.refresh_status()` → `pypacker_v4_1.py::Application.refresh_status` (resolved)

### `pypacker_v4_1.py::Application.descendant_files`
- L465:26 [3] `self.descendant_files()` → `pypacker_v4_1.py::Application.descendant_files` (resolved)

### `pypacker_v4_1.py::Application.redraw`
- L471:30 [2] `self.descendant_files()` → `pypacker_v4_1.py::Application.descendant_files` (resolved)
- L479:8 [7] `self.refresh_status()` → `pypacker_v4_1.py::Application.refresh_status` (resolved)

### `pypacker_v4_1.py::Application.toggle`
- L482:16 [1] `self.descendant_files()` → `pypacker_v4_1.py::Application.descendant_files` (resolved)
- L486:8 [3] `self.redraw()` → `pypacker_v4_1.py::Application.redraw` (resolved)

### `pypacker_v4_1.py::Application.on_click`
- L496:8 [5] `self.toggle()` → `pypacker_v4_1.py::Application.toggle` (resolved)

### `pypacker_v4_1.py::Application.on_space`
- L502:24 [3] `self.descendant_files()` → `pypacker_v4_1.py::Application.descendant_files` (resolved)
- L506:8 [5] `self.redraw()` → `pypacker_v4_1.py::Application.redraw` (resolved)

### `pypacker_v4_1.py::Application.set_all`
- L512:8 [1] `self.redraw()` → `pypacker_v4_1.py::Application.redraw` (resolved)

### `pypacker_v4_1.py::Application.preview_split`
- L537:15 [1] `self.selected_and_budget()` → `pypacker_v4_1.py::Application.selected_and_budget` (resolved)
- L541:16 [2] `plan_parts()` → `pypacker_v4_1.py::plan_parts` (resolved)

### `pypacker_v4_1.py::Application.export_split`
- L552:15 [1] `self.selected_and_budget()` → `pypacker_v4_1.py::Application.selected_and_budget` (resolved)
- L564:29 [6] `export_structured()` → `pypacker_v4_1.py::export_structured` (resolved)

### `pypacker_v4_1.py::Application.export`
- L589:19 [9] `make_markdown()` → `pypacker_v4_1.py::make_markdown` (resolved)

## Reverse Call Graph

### `packer_v4_1_analysis.py::text`
- `packer_v4_1_analysis.py::Outline.block` (14箇所)
- `packer_v4_1_analysis.py::analyze_project`

### `packer_v4_1_analysis.py::Outline.add`
- `packer_v4_1_analysis.py::Outline.block` (11箇所)

### `packer_v4_1_analysis.py::Outline.block`
- `packer_v4_1_analysis.py::Outline.block` (10箇所)

### `packer_v4_1_analysis.py::analyze_project`
- `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::plan_parts`

### `packer_v4_1_analysis.py::render_analysis`
- `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::discover`
- `pypacker_v4_1.py::Application.choose_folder`

### `pypacker_v4_1.py::name_for`
- `pypacker_v4_1.py::build_aliases`

### `pypacker_v4_1.py::unparse`
- `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`
- `pypacker_v4_1.py::function_signature` (7箇所)

### `pypacker_v4_1.py::function_signature`
- `pypacker_v4_1.py::DefinitionVisitor.function`

### `pypacker_v4_1.py::DefinitionVisitor.function`
- `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`
- `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`

### `pypacker_v4_1.py::analyze`
- `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::dependencies`
- `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::build_aliases`
- `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::estimate_tokens`
- `pypacker_v4_1.py::plan_parts` (2箇所)

### `pypacker_v4_1.py::plan_parts`
- `pypacker_v4_1.py::Application.preview_split`
- `pypacker_v4_1.py::export_structured`

### `pypacker_v4_1.py::export_structured`
- `pypacker_v4_1.py::Application.export_split`

### `pypacker_v4_1.py::make_markdown`
- `pypacker_v4_1.py::Application.export`
- `pypacker_v4_1.py::export_structured` (2箇所)

### `pypacker_v4_1.py::Application.build`
- `pypacker_v4_1.py::Application.__init__`

### `pypacker_v4_1.py::Application.load`
- `pypacker_v4_1.py::Application.choose_files`
- `pypacker_v4_1.py::Application.choose_folder`

### `pypacker_v4_1.py::Application.descendant_files`
- `pypacker_v4_1.py::Application.descendant_files`
- `pypacker_v4_1.py::Application.on_space`
- `pypacker_v4_1.py::Application.redraw`
- `pypacker_v4_1.py::Application.toggle`

### `pypacker_v4_1.py::Application.redraw`
- `pypacker_v4_1.py::Application.on_space`
- `pypacker_v4_1.py::Application.set_all`
- `pypacker_v4_1.py::Application.toggle`

### `pypacker_v4_1.py::Application.toggle`
- `pypacker_v4_1.py::Application.on_click`

### `pypacker_v4_1.py::Application.refresh_status`
- `pypacker_v4_1.py::Application.load`
- `pypacker_v4_1.py::Application.redraw`

### `pypacker_v4_1.py::Application.selected_and_budget`
- `pypacker_v4_1.py::Application.export_split`
- `pypacker_v4_1.py::Application.preview_split`

## Function Summary

### `packer_v4_1_analysis.py::text`
- Location: `packer_v4_1_analysis.py:10`
- Inputs: `node`
- Processing:
  - L11: TRY (exception propagation not analyzed)
  - L12: return ast.unparse(node)
  - L13: EXCEPT (ValueError, TypeError, RecursionError)
  - L14: return '?'
- Output: `ast.unparse(node)`, `'?'`
- Calls: (なし)
- Called by: `packer_v4_1_analysis.py::Outline.block` (14箇所), `packer_v4_1_analysis.py::analyze_project`

### `packer_v4_1_analysis.py::Outline.__init__`
- Location: `packer_v4_1_analysis.py:52`
- Inputs: `self`
- Processing:
  - L53: self.lines = []
  - L54: self.flows = []
  - L55: self.returns = []
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::Outline.add`
- Location: `packer_v4_1_analysis.py:57`
- Inputs: `self`, `node`, `depth`, `label`
- Processing:
  - L58: self.lines.append('  ' * depth + f'L{node.lineno}: {label}')
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: `packer_v4_1_analysis.py::Outline.block` (11箇所)

### `packer_v4_1_analysis.py::Outline.block`
- Location: `packer_v4_1_analysis.py:60`
- Inputs: `self`, `statements`, `depth`, `conditional`
- Processing:
  - L61: FOR node IN statements
  - L62: IF isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
  - L63: self.add(node, depth, 'DEFINE ' + node.name + ' (body not executed here)')
  - L64: continue
  - L65: IF isinstance(node, ast.If)
  - L66: self.add(node, depth, 'IF ' + text(node.test))
  - L67: self.block(node.body, depth + 1, True)
  - L68: IF node.orelse
  - L69: self.add(node, depth, 'ELSE')
  - L70: self.block(node.orelse, depth + 1, True)
  - L65: ELSE
  - L71: IF isinstance(node, (ast.For, ast.AsyncFor, ast.While))
  - L72: header = 'WHILE ' + text(node.test) if isinstance(node, ast.While) else 'FOR ' + text(node.target) + ' IN ' + text(node.iter)
  - L73: self.add(node, depth, header)
  - L74: self.block(node.body, depth + 1, True)
  - … 残り37行はExecution Outlineを参照
- Output: (明示的returnなし)
- Calls: `packer_v4_1_analysis.py::Outline.add` (11箇所), `packer_v4_1_analysis.py::Outline.block` (10箇所), `packer_v4_1_analysis.py::text` (14箇所)
- Called by: `packer_v4_1_analysis.py::Outline.block` (10箇所)

### `packer_v4_1_analysis.py::Calls.__init__`
- Location: `packer_v4_1_analysis.py:111`
- Inputs: `self`
- Processing:
  - L112: self.calls = []
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::Calls.visit_Call`
- Location: `packer_v4_1_analysis.py:113`
- Inputs: `self`, `node`
- Processing:
  - L114: self.calls.append(node)
  - L115: self.generic_visit(node)
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::Calls.visit_FunctionDef`
- Location: `packer_v4_1_analysis.py:116`
- Inputs: `self`, `node`
- Processing:
  - L117: return
- Output: `None`
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::Calls.visit_ClassDef`
- Location: `packer_v4_1_analysis.py:119`
- Inputs: `self`, `node`
- Processing:
  - L120: return
- Output: `None`
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::Calls.visit_Lambda`
- Location: `packer_v4_1_analysis.py:121`
- Inputs: `self`, `node`
- Processing:
  - L122: return
- Output: `None`
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::analyze_project`
- Location: `packer_v4_1_analysis.py:125`
- Inputs: `root`, `selected`
- Processing:
  - L126: root = Path(root).resolve()
  - L127: result = ProjectAnalysis()
  - L128: modules = {}
  - L129: trees = {}
  - L130: imports = {}
  - L131: FOR path IN sorted(set((Path(p).resolve() for p in selected)))
  - L132: rel = path.relative_to(root).as_posix()
  - L133: mod = '.'.join(Path(rel).with_suffix('').parts)
  - L134: IF mod.endswith('.__init__')
  - L135: mod = mod[:-9]
  - L136: modules[mod] = rel
  - L137: IF mod.startswith('src.')
  - L138: modules.setdefault(mod[4:], rel)
  - L139: TRY (exception propagation not analyzed)
  - L140: WITH tokenize.open(path)
  - … 残り94行はExecution Outlineを参照
- Output: `result`
- Calls: `packer_v4_1_analysis.py::text`
- Called by: `pypacker_v4_1.py::make_markdown`, `pypacker_v4_1.py::plan_parts`

### `packer_v4_1_analysis.py::render_analysis`
- Location: `packer_v4_1_analysis.py:255`
- Inputs: `result`, `sections`, `files`
- Processing:
  - L256: 'Compact output by default; detail section exposes every recorded call.'
  - L257: from collections import Counter
  - L258: files = set(files) if files is not None else None
  - L259: funcs = [f for f in result.functions.values() if files is None or f.file in files]
  - L260: calls = [c for c in result.calls if files is None or c.file in files]
  - L261: detail = 'detail' in sections
  - L262: reverse = defaultdict(list)
  - L263: FOR c IN result.calls
  - L264: IF c.callee
  - L265: reverse[c.callee].append(c)
  - L267: DEFINE grouped (body not executed here)
  - L272: DEFINE noteworthy (body not executed here)
  - L281: out = []
  - L282: IF 'callgraph' in sections
  - L283: out += ['## Call Graph', '', '> 通常表示はプロジェクト内で解決できた呼び出しのみ。実行順序は保証しません。', '']
  - … 残り50行はExecution Outlineを参照
- Output: `'\n'.join(out)`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::make_markdown`, `pypacker_v4_1.py::plan_parts`

### `packer_v4_1_analysis.py::render_analysis.grouped`
- Location: `packer_v4_1_analysis.py:267`
- Inputs: `items`, `key`
- Processing:
  - L268: counts = Counter((key(c) for c in items))
  - L269: return [f'`{name}`' + (f' ({n}箇所)' if n > 1 else '') for name, n in sorted(counts.items())]
- Output: `[f'`{name}`' + (f' ({n}箇所)' if n > 1 else '') for name, n in sorted(counts.items())]`
- Calls: (なし)
- Called by: (解析対象内になし)

### `packer_v4_1_analysis.py::render_analysis.noteworthy`
- Location: `packer_v4_1_analysis.py:272`
- Inputs: `c`
- Processing:
  - L273: return c.resolution == 'ambiguous' or (c.resolution == 'unresolved' and (c.expression in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__') or c.expression.startswith('getattr(') or ('.' not in c.expression and c.expression not in dir(builtins))))
- Output: `c.resolution == 'ambiguous' or (c.resolution == 'unresolved' and (c.expression in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__') or c.expression.startswith('getattr(') or ('.' not in c.expression and c.expression not in dir(builtins))))`
- Calls: (なし)
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::discover`
- Location: `pypacker_v4_1.py:27`
- Inputs: `folder`
- Processing:
  - L28: found = []
  - L29: FOR (here, dirs, names) IN os.walk(folder, followlinks=False)
  - L30: dirs[:] = sorted((x for x in dirs if x not in EXCLUDED and (not x.startswith('.')) and (not (Path(here) / x).is_symlink())))
  - L32: found.extend(((Path(here) / n).resolve() for n in sorted(names) if n.lower().endswith('.py') and (not (Path(here) / n).is_symlink())))
  - L34: return sorted(found)
- Output: `sorted(found)`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::Application.choose_folder`

### `pypacker_v4_1.py::name_for`
- Location: `pypacker_v4_1.py:37`
- Inputs: `path`, `root`
- Processing:
  - L38: bits = list(path.relative_to(root).with_suffix('').parts)
  - L39: IF bits[-1] == '__init__'
  - L40: bits.pop()
  - L41: names = ['.'.join(bits)] if bits else []
  - L42: IF len(bits) > 1 and bits[0] == 'src'
  - L43: names.append('.'.join(bits[1:]))
  - L44: return [n for n in names if n]
- Output: `[n for n in names if n]`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::build_aliases`

### `pypacker_v4_1.py::unparse`
- Location: `pypacker_v4_1.py:47`
- Inputs: `node`
- Processing:
  - L48: TRY (exception propagation not analyzed)
  - L49: return ast.unparse(node)
  - L50: EXCEPT (ValueError, RecursionError, TypeError)
  - L51: return '?'
- Output: `ast.unparse(node)`, `'?'`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`, `pypacker_v4_1.py::function_signature` (7箇所)

### `pypacker_v4_1.py::function_signature`
- Location: `pypacker_v4_1.py:54`
- Inputs: `node`
- Processing:
  - L55: args = node.args
  - L56: pos = args.posonlyargs + args.args
  - L57: defaults = [None] * (len(pos) - len(args.defaults)) + args.defaults
  - L58: items = []
  - L59: FOR (i, (arg, default)) IN enumerate(zip(pos, defaults))
  - L60: text = arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')
  - L61: IF default is not None
  - L62: text += '=' + unparse(default)
  - L63: items.append(text)
  - L64: IF args.posonlyargs and i + 1 == len(args.posonlyargs)
  - L65: items.append('/')
  - L66: IF args.vararg
  - L67: items.append('*' + args.vararg.arg + (': ' + unparse(args.vararg.annotation) if args.vararg.annotation else ''))
  - L66: ELSE
  - L68: IF args.kwonlyargs
  - … 残り10行はExecution Outlineを参照
- Output: `heading + '(' + ', '.join(items) + ')' + (' -> ' + unparse(node.returns) if node.returns else '')`
- Calls: `pypacker_v4_1.py::unparse` (7箇所)
- Called by: `pypacker_v4_1.py::DefinitionVisitor.function`

### `pypacker_v4_1.py::DefinitionVisitor.__init__`
- Location: `pypacker_v4_1.py:82`
- Inputs: `self`
- Processing:
  - L83: self.scope = []
  - L84: self.items = []
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`
- Location: `pypacker_v4_1.py:86`
- Inputs: `self`, `node`
- Processing:
  - L87: full = '.'.join(self.scope + [node.name])
  - L88: self.items.append((node.lineno, 'class ' + full + '(' + ', '.join((unparse(x) for x in node.bases)) + ')'))
  - L89: self.scope.append(node.name)
  - L90: self.generic_visit(node)
  - L91: self.scope.pop()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::unparse`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`
- Location: `pypacker_v4_1.py:93`
- Inputs: `self`, `node`
- Processing:
  - L94: self.function(node)
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::DefinitionVisitor.function`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`
- Location: `pypacker_v4_1.py:96`
- Inputs: `self`, `node`
- Processing:
  - L97: self.function(node)
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::DefinitionVisitor.function`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::DefinitionVisitor.function`
- Location: `pypacker_v4_1.py:99`
- Inputs: `self`, `node`
- Processing:
  - L100: full = '.'.join(self.scope + [node.name])
  - L101: self.items.append((node.lineno, function_signature(node) + ('  [' + full + ']' if self.scope else '')))
  - L102: self.scope.append(node.name)
  - L103: self.generic_visit(node)
  - L104: self.scope.pop()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::function_signature`
- Called by: `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`, `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`

### `pypacker_v4_1.py::analyze`
- Location: `pypacker_v4_1.py:107`
- Inputs: `path`
- Processing:
  - L108: info = {'path': path, 'source': '', 'classes': [], 'imports': [], 'error': None}
  - L109: TRY (exception propagation not analyzed)
  - L110: WITH tokenize.open(path)
  - L111: info['source'] = fp.read()
  - L112: tree = ast.parse(info['source'], filename=str(path))
  - L113: collector = DefinitionVisitor()
  - L114: collector.visit(tree)
  - L115: info['classes'] = sorted(collector.items)
  - L116: FOR node IN ast.walk(tree)
  - L117: IF isinstance(node, ast.Import)
  - L118: FOR a IN node.names
  - L119: statement = 'import ' + a.name + (' as ' + a.asname if a.asname else '')
  - L120: info['imports'].append((node.lineno, statement, a.name, (), 0))
  - L117: ELSE
  - L121: IF isinstance(node, ast.ImportFrom)
  - … 残り7行はExecution Outlineを参照
- Output: `info`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::make_markdown`, `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::dependencies`
- Location: `pypacker_v4_1.py:133`
- Inputs: `info`, `root`, `aliases`
- Processing:
  - L134: 'Resolve static local imports without spurious parent __init__ dependencies.'
  - L135: parts = list(info['path'].relative_to(root).with_suffix('').parts)
  - L136: parts.pop()
  - L137: packages = [parts]
  - L138: IF parts and parts[0] == 'src'
  - L139: packages.append(parts[1:])
  - L140: hits = defaultdict(list)
  - L141: FOR (line, statement, mod, names, level) IN info['imports']
  - L142: candidates = []
  - L143: IF level
  - L144: FOR pkg IN packages
  - L145: IF level > len(pkg)
  - L146: continue
  - L147: base = '.'.join(pkg[:len(pkg) - level + 1] + ([mod] if mod else []))
  - L148: candidates.append(base)
  - … 残り19行はExecution Outlineを参照
- Output: `hits`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::make_markdown`, `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::build_aliases`
- Location: `pypacker_v4_1.py:170`
- Inputs: `root`, `known`, `inspected`
- Processing:
  - L171: 'Detect an import prefix (e.g. `lognet`) even if repository folder is `git_lognet`.'
  - L172: aliases = defaultdict(set)
  - L173: raw = defaultdict(set)
  - L174: FOR path IN known
  - L175: FOR name IN name_for(path, root)
  - L176: raw[name].add(path)
  - L177: aliases[name].add(path)
  - L178: top_candidates = set()
  - L179: FOR info IN inspected
  - L180: FOR (_line, _stmt, mod, _names, level) IN info['imports']
  - L181: IF not level and '.' in mod
  - L182: prefix, suffix = mod.split('.', 1)
  - L183: IF prefix != 'src' and suffix in raw
  - L184: top_candidates.add(prefix)
  - L185: FOR prefix IN top_candidates
  - … 残り3行はExecution Outlineを参照
- Output: `aliases`
- Calls: `pypacker_v4_1.py::name_for`
- Called by: `pypacker_v4_1.py::make_markdown`, `pypacker_v4_1.py::plan_parts`

### `pypacker_v4_1.py::estimate_tokens`
- Location: `pypacker_v4_1.py:191`
- Inputs: `text`
- Processing:
  - L192: 'Rough budget ONLY, not a model-specific tokenizer.'
  - L193: return max(1, (len(text) + 2) // 3)
- Output: `max(1, (len(text) + 2) // 3)`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::plan_parts` (2箇所)

### `pypacker_v4_1.py::plan_parts`
- Location: `pypacker_v4_1.py:196`
- Inputs: `root`, `selected`, `known`, `budget`, `sections`
- Processing:
  - L197: 'Keep folders together when possible; use import affinity to choose a bin.'
  - L198: root = Path(root).resolve()
  - L199: selected = sorted(set(selected))
  - L200: infos = [analyze(p) for p in selected]
  - L201: alias = build_aliases(root, known, infos)
  - L202: graph = {d['path']: set(dependencies(d, root, alias)) & set(selected) for d in infos}
  - L203: costs = {d['path']: estimate_tokens(d['source']) + 80 for d in infos}
  - L204: extra = set(sections or ()) & {'callgraph', 'reverse', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'}
  - L205: IF extra
  - L206: analysis = analyze_project(root, selected)
  - L207: FOR path IN selected
  - L208: relpath = path.relative_to(root).as_posix()
  - L209: costs[path] += estimate_tokens(render_analysis(analysis, extra, {relpath}))
  - L210: groups = defaultdict(list)
  - L211: FOR p IN selected
  - … 残り28行はExecution Outlineを参照
- Output: `bins`
- Calls: `packer_v4_1_analysis.py::analyze_project`, `packer_v4_1_analysis.py::render_analysis`, `pypacker_v4_1.py::analyze`, `pypacker_v4_1.py::build_aliases`, `pypacker_v4_1.py::dependencies`, `pypacker_v4_1.py::estimate_tokens` (2箇所)
- Called by: `pypacker_v4_1.py::Application.preview_split`, `pypacker_v4_1.py::export_structured`

### `pypacker_v4_1.py::export_structured`
- Location: `pypacker_v4_1.py:243`
- Inputs: `root`, `selected`, `known`, `sections`, `dest`, `budget`
- Processing:
  - L244: 'Produce index + per-part MD. Return written paths.'
  - L245: dest = Path(dest)
  - L246: dest.mkdir(parents=True, exist_ok=True)
  - L247: prefix = root.name + '_bundle'
  - L248: plans = plan_parts(root, selected, known, budget, sections)
  - L249: index_sections = set(sections) - {'source', 'summary', 'execution', 'dataflow'}
  - L250: IF not index_sections
  - L251: index_sections = {'overview', 'files', 'dependencies'}
  - L252: index_text = make_markdown(root, selected, known, index_sections)
  - L253: index_text += '\n## 分割ファイル案内\n\n'
  - L254: written = []
  - L255: IF 'source' in sections or set(sections) & {'summary', 'execution', 'dataflow'}
  - L256: FOR (no, part) IN enumerate(plans, 1)
  - L257: filename = f'{prefix}_part{no:02d}.md'
  - L258: index_text += f'- `{filename}`: {len(part['paths'])}ファイル、推定{part['weight']:,}トークン'
  - … 残り14行はExecution Outlineを参照
- Output: `([index] + written, plans)`
- Calls: `pypacker_v4_1.py::make_markdown` (2箇所), `pypacker_v4_1.py::plan_parts`
- Called by: `pypacker_v4_1.py::Application.export_split`

### `pypacker_v4_1.py::make_markdown`
- Location: `pypacker_v4_1.py:275`
- Inputs: `root`, `selected`, `known`, `sections`
- Processing:
  - L276: 'Build one Markdown. sections is a set of keys in SECTIONS.'
  - L277: chosen = set(sections if sections is not None else (k for k, _ in SECTIONS))
  - L278: root = Path(root).resolve()
  - L279: selected = sorted({Path(x).resolve() for x in selected})
  - L280: known = sorted({Path(x).resolve() for x in known})
  - L281: IF not selected or not chosen
  - L282: raise ValueError('ファイルと収録内容をそれぞれ1つ以上選択してください。')
  - L283: IF any((not p.is_file() or not p.is_relative_to(root) for p in selected))
  - L284: raise ValueError('選択ファイルが存在しないかルート外です。')
  - L285: details = [analyze(path) for path in selected]
  - L286: rel = lambda p: p.relative_to(root).as_posix()
  - L287: out = ['# Python Project Source Bundle', '', '> Python ASTを用いた静的解析です。コードの実行はしていません。', '> 依存関係はimportからの推定です。呼び出し関係は静的に解決可能な範囲で表示します。', '']
  - L290: IF 'overview' in chosen
  - L291: out += ['## 概要', '', '- 生成日時: ' + datetime.now().astimezone().isoformat(timespec='seconds'), '- ルートフォルダ: `' + root.name + '`', '- 収録Pythonファイル数: ' + str(len(selected)), '- 収録ソース文字数: ' + format(sum((len(d['source']) for d in details)), ','), '']
  - L296: IF 'files' in chosen
  - … 残り38行はExecution Outlineを参照
- Output: `'\n'.join(out) + '\n'`
- Calls: `packer_v4_1_analysis.py::analyze_project`, `packer_v4_1_analysis.py::render_analysis`, `pypacker_v4_1.py::analyze`, `pypacker_v4_1.py::build_aliases`, `pypacker_v4_1.py::dependencies`
- Called by: `pypacker_v4_1.py::Application.export`, `pypacker_v4_1.py::export_structured` (2箇所)

### `pypacker_v4_1.py::Application.__init__`
- Location: `pypacker_v4_1.py:340`
- Inputs: `self`
- Processing:
  - L341: super().__init__()
  - L342: self.title('PyProject Markdown Packer v4.1')
  - L343: self.geometry('1120x820')
  - L344: self.minsize(720, 530)
  - L345: self.root_folder = None
  - L346: self.files = []
  - L347: self.checked = {}
  - L348: self.node_path = {}
  - L349: self.folder_nodes = set()
  - L350: self.file_nodes = {}
  - L351: self.section_vars = {key: tk.BooleanVar(value=key != 'detail') for key, _ in SECTIONS}
  - L352: self.build()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.build`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.build`
- Location: `pypacker_v4_1.py:354`
- Inputs: `self`
- Processing:
  - L355: layout = ttk.Frame(self, padding=12)
  - L356: layout.pack(fill='both', expand=True)
  - L357: ttk.Label(layout, text='Pythonプロジェクト → Markdown', font=('', 16, 'bold')).pack(anchor='w')
  - L358: row = ttk.Frame(layout)
  - L359: row.pack(fill='x', pady=(10, 4))
  - L360: ttk.Button(row, text='フォルダを選択', command=self.choose_folder).pack(side='left', padx=(0, 8))
  - L361: ttk.Button(row, text='Pythonファイルを選択（複数可）', command=self.choose_files).pack(side='left')
  - L362: self.location = tk.StringVar(value='対象が未選択です。')
  - L363: ttk.Label(layout, textvariable=self.location, wraplength=960).pack(anchor='w', pady=3)
  - L364: options = ttk.LabelFrame(layout, text='Markdownに収録する内容')
  - L365: options.pack(fill='x', pady=(10, 8))
  - L366: FOR (i, (key, label)) IN enumerate(SECTIONS)
  - L367: ttk.Checkbutton(options, text=label, variable=self.section_vars[key], command=self.refresh_status).grid(row=i // 3, column=i % 3, sticky='w', padx=14, pady=5)
  - L370: split_row = ttk.Frame(layout)
  - L371: split_row.pack(fill='x', pady=(1, 7))
  - … 残り29行はExecution Outlineを参照
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: `pypacker_v4_1.py::Application.__init__`

### `pypacker_v4_1.py::Application.choose_folder`
- Location: `pypacker_v4_1.py:403`
- Inputs: `self`
- Processing:
  - L404: folder = filedialog.askdirectory(parent=self, title='Pythonプロジェクトを選択')
  - L405: IF folder
  - L406: root = Path(folder).resolve()
  - L407: self.load(root, discover(root))
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.load`, `pypacker_v4_1.py::discover`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.choose_files`
- Location: `pypacker_v4_1.py:409`
- Inputs: `self`
- Processing:
  - L410: names = filedialog.askopenfilenames(parent=self, title='Pythonファイルを選択', filetypes=[('Pythonファイル', '*.py')])
  - L412: IF not names
  - L413: return
  - L414: files = [Path(n).resolve() for n in names]
  - L415: TRY (exception propagation not analyzed)
  - L416: root = Path(os.path.commonpath([str(p.parent) for p in files]))
  - L417: EXCEPT ValueError
  - L418: messagebox.showerror('エラー', '異なるドライブ間のファイルはまとめられません。')
  - L419: return
  - L420: self.load(root, files)
- Output: `None`, `None`
- Calls: `pypacker_v4_1.py::Application.load`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.load`
- Location: `pypacker_v4_1.py:422`
- Inputs: `self`, `root`, `files`
- Processing:
  - L423: self.root_folder = root
  - L424: self.files = sorted(set(files))
  - L425: self.checked = {p: True for p in self.files}
  - L426: self.node_path.clear()
  - L427: self.folder_nodes.clear()
  - L428: self.file_nodes.clear()
  - L429: self.tree.delete(*self.tree.get_children())
  - L431: root_id = 'folder:root'
  - L432: self.node_path[root_id] = root
  - L433: self.folder_nodes.add(root_id)
  - L434: self.tree.insert('', 'end', iid=root_id, text='☑  ' + root.name + '/', open=True)
  - L435: dir_ids = {(): root_id}
  - L436: FOR (index, path) IN enumerate(self.files)
  - L437: parts = path.relative_to(root).parts
  - L438: parent = root_id
  - … 残り20行はExecution Outlineを参照
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.refresh_status`
- Called by: `pypacker_v4_1.py::Application.choose_files`, `pypacker_v4_1.py::Application.choose_folder`

### `pypacker_v4_1.py::Application.descendant_files`
- Location: `pypacker_v4_1.py:460`
- Inputs: `self`, `iid`
- Processing:
  - L461: IF iid not in self.folder_nodes
  - L462: return [self.node_path[iid]]
  - L463: result = []
  - L464: FOR child IN self.tree.get_children(iid)
  - L465: result.extend(self.descendant_files(child))
  - L466: return result
- Output: `[self.node_path[iid]]`, `result`
- Calls: `pypacker_v4_1.py::Application.descendant_files`
- Called by: `pypacker_v4_1.py::Application.descendant_files`, `pypacker_v4_1.py::Application.on_space`, `pypacker_v4_1.py::Application.redraw`, `pypacker_v4_1.py::Application.toggle`

### `pypacker_v4_1.py::Application.redraw`
- Location: `pypacker_v4_1.py:468`
- Inputs: `self`
- Processing:
  - L469: FOR (iid, path) IN self.node_path.items()
  - L470: IF iid in self.folder_nodes
  - L471: descendants = self.descendant_files(iid)
  - L472: count = sum((self.checked.get(p, False) for p in descendants))
  - L473: marker = '☑' if count == len(descendants) and descendants else '☐' if count == 0 else '◩'
  - L474: name = (self.root_folder.name if iid == 'folder:root' else path.name) + '/'
  - L470: ELSE
  - L476: marker = '☑' if self.checked[path] else '☐'
  - L477: name = path.name
  - L478: self.tree.item(iid, text=f'{marker}  {name}')
  - L479: self.refresh_status()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.descendant_files`, `pypacker_v4_1.py::Application.refresh_status`
- Called by: `pypacker_v4_1.py::Application.on_space`, `pypacker_v4_1.py::Application.set_all`, `pypacker_v4_1.py::Application.toggle`

### `pypacker_v4_1.py::Application.toggle`
- Location: `pypacker_v4_1.py:481`
- Inputs: `self`, `iid`
- Processing:
  - L482: paths = self.descendant_files(iid)
  - L483: target = not all((self.checked[p] for p in paths))
  - L484: FOR p IN paths
  - L485: self.checked[p] = target
  - L486: self.redraw()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.descendant_files`, `pypacker_v4_1.py::Application.redraw`
- Called by: `pypacker_v4_1.py::Application.on_click`

### `pypacker_v4_1.py::Application.on_click`
- Location: `pypacker_v4_1.py:488`
- Inputs: `self`, `event`
- Processing:
  - L489: iid = self.tree.identify_row(event.y)
  - L490: IF not iid or iid not in self.node_path
  - L491: return
  - L492: IF self.tree.identify_region(event.x, event.y) != 'tree'
  - L493: return
  - L494: IF 'indicator' in self.tree.identify_element(event.x, event.y).lower()
  - L495: return
  - L496: self.toggle(iid)
- Output: `None`, `None`, `None`
- Calls: `pypacker_v4_1.py::Application.toggle`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.on_space`
- Location: `pypacker_v4_1.py:498`
- Inputs: `self`, `_event`
- Processing:
  - L499: ids = self.tree.selection()
  - L500: seen = set()
  - L501: FOR iid IN ids
  - L502: FOR path IN self.descendant_files(iid)
  - L503: IF path not in seen
  - L504: self.checked[path] = not self.checked[path]
  - L505: seen.add(path)
  - L506: self.redraw()
  - L507: return 'break'
- Output: `'break'`
- Calls: `pypacker_v4_1.py::Application.descendant_files`, `pypacker_v4_1.py::Application.redraw`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.set_all`
- Location: `pypacker_v4_1.py:509`
- Inputs: `self`, `flag`
- Processing:
  - L510: FOR p IN self.checked
  - L511: self.checked[p] = flag
  - L512: self.redraw()
- Output: (明示的returnなし)
- Calls: `pypacker_v4_1.py::Application.redraw`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.refresh_status`
- Location: `pypacker_v4_1.py:514`
- Inputs: `self`
- Processing:
  - L515: n = sum(self.checked.values())
  - L516: sections = sum((v.get() for v in self.section_vars.values()))
  - L517: self.status.set(f'選択 {n}/{len(self.files)} ファイル、収録内容 {sections}/{len(SECTIONS)} 項目')
- Output: (明示的returnなし)
- Calls: (なし)
- Called by: `pypacker_v4_1.py::Application.load`, `pypacker_v4_1.py::Application.redraw`

### `pypacker_v4_1.py::Application.selected_and_budget`
- Location: `pypacker_v4_1.py:519`
- Inputs: `self`
- Processing:
  - L520: IF self.root_folder is None
  - L521: messagebox.showwarning('未選択', 'プロジェクトを先に指定してください。')
  - L522: return None
  - L523: TRY (exception propagation not analyzed)
  - L524: budget = int(self.token_budget.get().strip())
  - L525: IF not 1000 <= budget <= 2000000
  - L526: raise ValueError
  - L527: EXCEPT ValueError
  - L528: messagebox.showerror('入力エラー', 'トークン予算は1000～2000000の整数を指定してください。')
  - L529: return None
  - L530: selected = [p for p in self.files if self.checked[p]]
  - L531: IF not selected
  - L532: messagebox.showwarning('未選択', '１つ以上のPythonファイルを選択してください。')
  - L533: return None
  - L534: return (selected, budget)
- Output: `None`, `None`, `None`, `(selected, budget)`
- Calls: (なし)
- Called by: `pypacker_v4_1.py::Application.export_split`, `pypacker_v4_1.py::Application.preview_split`

### `pypacker_v4_1.py::Application.preview_split`
- Location: `pypacker_v4_1.py:536`
- Inputs: `self`
- Processing:
  - L537: args = self.selected_and_budget()
  - L538: IF args is None
  - L539: return
  - L540: selected, budget = args
  - L541: plans = plan_parts(self.root_folder, selected, self.files, budget, {k for k, v in self.section_vars.items() if v.get()})
  - L542: lines = [f'提案: {len(plans)}分割（目標: {budget:,}トークン/分割）', '※ 推定値であり、Copilotの上限を示しません。', '']
  - L544: FOR (i, part) IN enumerate(plans, 1)
  - L545: folders = sorted({p.relative_to(self.root_folder).parts[0] for p in part['paths']})
  - L546: warning = '【予算超過】' if part['oversize'] else ''
  - L547: lines.append(f'Part {i}: {part['weight']:,}トークン / {len(part['paths'])}ファイル {warning}')
  - L548: lines.append('  ' + ', '.join(folders))
  - L549: messagebox.showinfo('構造分割の提案', '\n'.join(lines))
- Output: `None`
- Calls: `pypacker_v4_1.py::Application.selected_and_budget`, `pypacker_v4_1.py::plan_parts`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.export_split`
- Location: `pypacker_v4_1.py:551`
- Inputs: `self`
- Processing:
  - L552: args = self.selected_and_budget()
  - L553: IF args is None
  - L554: return
  - L555: selected, budget = args
  - L556: sections = {key for key, var in self.section_vars.items() if var.get()}
  - L557: IF not sections
  - L558: messagebox.showwarning('未選択', '収録内容を1つ以上指定してください。')
  - L559: return
  - L560: folder = filedialog.askdirectory(parent=self, title='分割Markdownの保存フォルダ')
  - L561: IF not folder
  - L562: return
  - L563: TRY (exception propagation not analyzed)
  - L564: written, plans = export_structured(self.root_folder, selected, self.files, sections, folder, budget)
  - L566: EXCEPT Exception
  - L567: messagebox.showerror('出力失敗', str(exc))
  - … 残り2行はExecution Outlineを参照
- Output: `None`, `None`, `None`, `None`
- Calls: `pypacker_v4_1.py::Application.selected_and_budget`, `pypacker_v4_1.py::export_structured`
- Called by: (解析対象内になし)

### `pypacker_v4_1.py::Application.export`
- Location: `pypacker_v4_1.py:572`
- Inputs: `self`
- Processing:
  - L573: IF not self.root_folder
  - L574: messagebox.showwarning('未選択', '最初にフォルダまたはファイルを選択してください。')
  - L575: return
  - L576: selected = [p for p in self.files if self.checked[p]]
  - L577: sections = {key for key, var in self.section_vars.items() if var.get()}
  - L578: IF not selected or not sections
  - L579: messagebox.showwarning('未選択', '収録するファイルと内容をそれぞれ選択してください。')
  - L580: return
  - L581: target = filedialog.asksaveasfilename(parent=self, title='Markdownを保存', defaultextension='.md', initialfile=self.root_folder.name + '_source_bundle.md', filetypes=[('Markdown', '*.md')])
  - L584: IF not target
  - L585: return
  - L586: TRY (exception propagation not analyzed)
  - L587: IF Path(target).suffix.lower() != '.md'
  - L588: raise ValueError('出力先は .md ファイルにしてください。')
  - L589: text = make_markdown(self.root_folder, selected, self.files, sections)
  - … 残り5行はExecution Outlineを参照
- Output: `None`, `None`, `None`, `None`
- Calls: `pypacker_v4_1.py::make_markdown`
- Called by: (解析対象内になし)

## Execution Outline

> 構文上の制御構造であり、実行トレースではありません。

### `packer_v4_1_analysis.py::text`
```text
L11: TRY (exception propagation not analyzed)
  L12: return ast.unparse(node)
L13: EXCEPT (ValueError, TypeError, RecursionError)
  L14: return '?'
```

### `packer_v4_1_analysis.py::Outline.__init__`
```text
L53: self.lines = []
L54: self.flows = []
L55: self.returns = []
```

### `packer_v4_1_analysis.py::Outline.add`
```text
L58: self.lines.append('  ' * depth + f'L{node.lineno}: {label}')
```

### `packer_v4_1_analysis.py::Outline.block`
```text
L61: FOR node IN statements
  L62: IF isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
    L63: self.add(node, depth, 'DEFINE ' + node.name + ' (body not executed here)')
    L64: continue
  L65: IF isinstance(node, ast.If)
    L66: self.add(node, depth, 'IF ' + text(node.test))
    L67: self.block(node.body, depth + 1, True)
    L68: IF node.orelse
      L69: self.add(node, depth, 'ELSE')
      L70: self.block(node.orelse, depth + 1, True)
  L65: ELSE
    L71: IF isinstance(node, (ast.For, ast.AsyncFor, ast.While))
      L72: header = 'WHILE ' + text(node.test) if isinstance(node, ast.While) else 'FOR ' + text(node.target) + ' IN ' + text(node.iter)
      L73: self.add(node, depth, header)
      L74: self.block(node.body, depth + 1, True)
      L75: IF node.orelse
        L76: self.add(node, depth, 'LOOP ELSE')
        L77: self.block(node.orelse, depth + 1, True)
    L71: ELSE
      L78: IF isinstance(node, (ast.With, ast.AsyncWith))
        L79: self.add(node, depth, 'WITH ' + ', '.join((text(x.context_expr) for x in node.items)))
        L80: self.block(node.body, depth + 1, conditional)
      L78: ELSE
        L81: IF isinstance(node, ast.Match)
          L82: self.add(node, depth, 'MATCH ' + text(node.subject))
          L83: FOR case IN node.cases
            L84: self.lines.append('  ' * (depth + 1) + 'CASE ' + text(case.pattern) + (' IF ' + text(case.guard) if case.guard else ''))
            L85: self.block(case.body, depth + 2, True)
        L81: ELSE
          L86: IF isinstance(node, ast.Try)
            L87: self.add(node, depth, 'TRY (exception propagation not analyzed)')
            L88: self.block(node.body, depth + 1, True)
            L89: FOR handler IN node.handlers
              L90: self.add(handler, depth, 'EXCEPT ' + (text(handler.type) if handler.type else ''))
              L91: self.block(handler.body, depth + 1, True)
            L92: IF node.orelse
              L93: self.block(node.orelse, depth + 1, True)
            L94: IF node.finalbody
              L95: self.add(node, depth, 'FINALLY')
              L96: self.block(node.finalbody, depth + 1, True)
          L86: ELSE
            L98: self.add(node, depth, text(node))
            L99: IF isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign))
              L100: target = ', '.join((text(t) for t in node.targets)) if isinstance(node, ast.Assign) else text(node.target)
              L101: value = getattr(node, 'value', None)
              L102: IF value is not None
                L103: self.flows.append((node.lineno, text(value), target, conditional))
            L99: ELSE
              L104: IF isinstance(node, ast.Return)
                L105: value = text(node.value) if node.value else 'None'
                L106: self.returns.append(value)
                L107: self.flows.append((node.lineno, value, 'return', conditional))
```

### `packer_v4_1_analysis.py::Calls.__init__`
```text
L112: self.calls = []
```

### `packer_v4_1_analysis.py::Calls.visit_Call`
```text
L114: self.calls.append(node)
L115: self.generic_visit(node)
```

### `packer_v4_1_analysis.py::Calls.visit_FunctionDef`
```text
L117: return
```

### `packer_v4_1_analysis.py::Calls.visit_ClassDef`
```text
L120: return
```

### `packer_v4_1_analysis.py::Calls.visit_Lambda`
```text
L122: return
```

### `packer_v4_1_analysis.py::analyze_project`
```text
L126: root = Path(root).resolve()
L127: result = ProjectAnalysis()
L128: modules = {}
L129: trees = {}
L130: imports = {}
L131: FOR path IN sorted(set((Path(p).resolve() for p in selected)))
  L132: rel = path.relative_to(root).as_posix()
  L133: mod = '.'.join(Path(rel).with_suffix('').parts)
  L134: IF mod.endswith('.__init__')
    L135: mod = mod[:-9]
  L136: modules[mod] = rel
  L137: IF mod.startswith('src.')
    L138: modules.setdefault(mod[4:], rel)
  L139: TRY (exception propagation not analyzed)
    L140: WITH tokenize.open(path)
      L141: tree = ast.parse(fp.read(), filename=rel)
    L142: trees[rel] = tree
  L143: EXCEPT (OSError, UnicodeError, SyntaxError, ValueError)
    L144: result.errors[rel] = f'{type(exc).__name__}: {exc}'
    L145: continue
  L146: bindings = {}
  L147: FOR node IN tree.body
    L148: IF isinstance(node, ast.Import)
      L149: FOR a IN node.names
        L150: bindings[a.asname or a.name.split('.')[0]] = a.name if a.asname else a.name.split('.')[0]
    L148: ELSE
      L151: IF isinstance(node, ast.ImportFrom)
        L152: package = mod if path.name == '__init__.py' else mod.rpartition('.')[0]
        L153: bits = package.split('.') if package else []
        L154: base = '.'.join(bits[:len(bits) - node.level + 1] + ([node.module] if node.module else [])) if node.level else node.module or ''
        L155: FOR a IN node.names
          L156: bindings[a.asname or a.name] = base + '.' + a.name if base else a.name
  L157: imports[rel] = bindings
  L158: DEFINE collect (body not executed here)
  L175: collect(tree.body)
L176: by_name = defaultdict(set)
L177: FOR (fid, fn) IN result.functions.items()
  L178: mod = next((m for m, r in modules.items() if r == fn.file), '')
  L179: by_name[fn.file, fn.name].add(fid)
  L180: IF mod
    L180: by_name[mod, fn.name].add(fid)
L181: FOR (fid, fn) IN result.functions.items()
  L182: visitor = Calls()
  L183: FOR statement IN fn.node.body
    L184: visitor.visit(statement)
  L185: FOR (order, node) IN enumerate(sorted(visitor.calls, key=lambda n: (n.lineno, n.col_offset)), 1)
    L186: expr = text(node.func)
    L187: call = CallInfo(fid, expr, fn.file, node.lineno, node.col_offset, order)
    L188: candidates = set()
    L189: bindings = imports.get(fn.file, {})
    L190: IF isinstance(node.func, ast.Name)
      L191: name = node.func.id
      L192: candidates |= by_name.get((fn.file, name), set())
      L193: imported = bindings.get(name)
      L194: IF imported
        L195: module, _, member = imported.rpartition('.')
        L196: candidates |= by_name.get((module, member), set())
        L197: IF not candidates and module not in modules
          L198: call.resolution = 'external'
      L199: IF not candidates and name in dir(__builtins__)
        L200: call.resolution = 'external'
    L190: ELSE
      L201: IF isinstance(node.func, ast.Attribute)
        L202: base = node.func.value
        L203: IF isinstance(base, ast.Name)
          L204: IF base.id in ('self', 'cls') and '.' in fn.name
            L205: cls = fn.name.rsplit('.', 1)[0]
            L206: candidates |= by_name.get((fn.file, cls + '.' + node.func.attr), set())
          L204: ELSE
            L208: module = bindings.get(base.id, base.id)
            L209: candidates |= by_name.get((module, node.func.attr), set())
            L210: IF not candidates and base.id in bindings and (module not in modules)
              L211: call.resolution = 'external'
    L213: builtin_names = set(dir(builtins))
    L214: routine_methods = {'append', 'extend', 'insert', 'pop', 'clear', 'remove', 'get', 'setdefault', 'update', 'items', 'keys', 'values', 'add', 'discard', 'sort', 'copy', 'split', 'rsplit', 'join', 'strip', 'rstrip', 'lstrip', 'startswith', 'endswith', 'lower', 'upper', 'replace', 'format', 'read', 'write', 'close', 'resolve', 'relative_to', 'as_posix', 'with_suffix', 'is_file', 'mkdir', 'write_text', 'stat', 'bind', 'pack', 'grid'}
    L222: IF not candidates and isinstance(node.func, ast.Name)
      L223: IF node.func.id in builtin_names
        L224: call.resolution = 'external'
        L225: call.reason = 'Python builtin'
      L223: ELSE
        L226: IF fn.file + '::' + node.func.id in result.functions
          L227: pass
        L226: ELSE
          L228: IF any((other.file == fn.file and other.name == node.func.id for other in result.functions.values()))
            L230: call.resolution = 'unresolved'
          L228: ELSE
            L231: IF any((isinstance(n, ast.ClassDef) and n.name == node.func.id for n in trees.get(fn.file, ast.Module(body=[], type_ignores=[])).body))
              L233: call.resolution = 'external'
              L234: call.reason = 'local class construction (method dispatch not analyzed)'
    L235: IF not candidates and isinstance(node.func, ast.Attribute)
      L236: IF node.func.attr in routine_methods
        L237: call.resolution = 'external'
        L238: call.reason = 'common method; receiver type not analyzed'
    L239: IF expr in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__')
      L240: call.resolution = 'unresolved'
      L241: call.reason = 'dynamic operation (not statically analyzed)'
    L242: IF len(candidates) == 1
      L243: call.callee = next(iter(candidates))
      L244: call.resolution = 'resolved'
    L242: ELSE
      L245: IF len(candidates) > 1
        L246: call.resolution = 'ambiguous'
        L247: call.reason = 'multiple candidate definitions'
      L245: ELSE
        L248: IF call.resolution == 'unresolved'
          L249: call.reason = 'dynamic or indirect call; target not proven'
    L250: fn.calls.append(call)
    L251: result.calls.append(call)
L252: return result
```

### `packer_v4_1_analysis.py::render_analysis`
```text
L256: 'Compact output by default; detail section exposes every recorded call.'
L257: from collections import Counter
L258: files = set(files) if files is not None else None
L259: funcs = [f for f in result.functions.values() if files is None or f.file in files]
L260: calls = [c for c in result.calls if files is None or c.file in files]
L261: detail = 'detail' in sections
L262: reverse = defaultdict(list)
L263: FOR c IN result.calls
  L264: IF c.callee
    L265: reverse[c.callee].append(c)
L267: DEFINE grouped (body not executed here)
L272: DEFINE noteworthy (body not executed here)
L281: out = []
L282: IF 'callgraph' in sections
  L283: out += ['## Call Graph', '', '> 通常表示はプロジェクト内で解決できた呼び出しのみ。実行順序は保証しません。', '']
  L285: FOR f IN funcs
    L286: visible = f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']
    L287: IF not visible and (not detail)
      L288: continue
    L289: out.append('### `' + f.id + '`')
    L290: out += [f'- L{c.line}:{c.column} [{c.order}] `{c.expression}()` → `{c.callee or c.resolution}` ({c.resolution})' for c in visible] or ['- 呼び出しなし']
    L293: out.append('')
L294: IF 'reverse' in sections
  L295: out += ['## Reverse Call Graph', '']
  L296: FOR f IN funcs
    L297: refs = reverse[f.id]
    L298: IF not refs and (not detail)
      L299: continue
    L300: out.append('### `' + f.id + '`')
    L301: out += ['- ' + x for x in grouped(refs, lambda c: c.caller)] or ['- 呼び出し元なし']
    L302: out.append('')
L303: IF 'summary' in sections
  L304: out += ['## Function Summary', '']
  L305: FOR f IN funcs
    L306: out += [f'### `{f.id}`', f'- Location: `{f.file}:{f.line}`', '- Inputs: ' + (', '.join(('`' + p + '`' for p in f.params)) or '(なし)'), '- Processing:']
    L309: out += ['  - ' + x.strip() for x in f.outline[:15]] or ['  - (なし)']
    L310: IF len(f.outline) > 15
      L311: out.append(f'  - … 残り{len(f.outline) - 15}行はExecution Outlineを参照')
    L312: relevant = f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']
    L313: out += ['- Output: ' + (', '.join(('`' + r + '`' for r in f.returns)) or '(明示的returnなし)'), '- Calls: ' + (', '.join(grouped(relevant, lambda c: c.callee or c.expression)) or '(なし)'), '- Called by: ' + (', '.join(grouped(reverse[f.id], lambda c: c.caller)) or '(解析対象内になし)'), '']
L316: IF 'execution' in sections
  L317: out += ['## Execution Outline', '', '> 構文上の制御構造であり、実行トレースではありません。', '']
  L318: FOR f IN funcs
    L319: out += [f'### `{f.id}`', '```text'] + (f.outline or ['(empty)']) + ['```', '']
L320: IF 'dataflow' in sections
  L321: out += ['## Simple DFG', '', '> 局所的な代入・返却のみ。副作用と分岐をまたぐ定義元は未解析です。', '']
  L322: FOR f IN funcs
    L323: out.append(f'### `{f.id}`')
    L324: out += [f'- Input: `{p}`' for p in f.params]
    L325: out += [f'- L{line}: `{src}` → `{dst}`' + (' [conditional]' if cond else '') for line, src, dst, cond in f.flows] or ['- 代入・returnなし']
    L327: out.append('')
L328: IF 'unresolved' in sections
  L329: out += ['## Unresolved References', '', '> 通常表示は動的操作・間接呼び出し・曖昧な候補のみ。未表示の呼び出しも内部には保持します。', '']
  L331: relevant = [c for c in calls if c.resolution in ('unresolved', 'ambiguous')]
  L332: IF not detail
    L333: relevant = [c for c in relevant if noteworthy(c)]
  L334: out += [f'- `{c.caller}` L{c.line}: `{c.expression}()` [{c.resolution}] {c.reason}' for c in relevant] or ['- なし']
  L336: out.append('')
L337: IF detail
  L338: out += ['## 詳細呼び出し一覧', '', '> すべての呼び出し候補。externalは外部・一般的な操作を含みます。', '']
  L340: out += [f'- `{c.caller}` L{c.line}: `{c.expression}()` → `{c.callee or c.resolution}` [{c.resolution}] {c.reason}' for c in calls] or ['- なし']
  L342: out.append('')
L343: IF result.errors
  L344: out += ['## 解析上の注意', ''] + [f'- `{p}`: {e}' for p, e in sorted(result.errors.items())] + ['']
L345: return '\n'.join(out)
```

### `packer_v4_1_analysis.py::render_analysis.grouped`
```text
L268: counts = Counter((key(c) for c in items))
L269: return [f'`{name}`' + (f' ({n}箇所)' if n > 1 else '') for name, n in sorted(counts.items())]
```

### `packer_v4_1_analysis.py::render_analysis.noteworthy`
```text
L273: return c.resolution == 'ambiguous' or (c.resolution == 'unresolved' and (c.expression in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__') or c.expression.startswith('getattr(') or ('.' not in c.expression and c.expression not in dir(builtins))))
```

### `pypacker_v4_1.py::discover`
```text
L28: found = []
L29: FOR (here, dirs, names) IN os.walk(folder, followlinks=False)
  L30: dirs[:] = sorted((x for x in dirs if x not in EXCLUDED and (not x.startswith('.')) and (not (Path(here) / x).is_symlink())))
  L32: found.extend(((Path(here) / n).resolve() for n in sorted(names) if n.lower().endswith('.py') and (not (Path(here) / n).is_symlink())))
L34: return sorted(found)
```

### `pypacker_v4_1.py::name_for`
```text
L38: bits = list(path.relative_to(root).with_suffix('').parts)
L39: IF bits[-1] == '__init__'
  L40: bits.pop()
L41: names = ['.'.join(bits)] if bits else []
L42: IF len(bits) > 1 and bits[0] == 'src'
  L43: names.append('.'.join(bits[1:]))
L44: return [n for n in names if n]
```

### `pypacker_v4_1.py::unparse`
```text
L48: TRY (exception propagation not analyzed)
  L49: return ast.unparse(node)
L50: EXCEPT (ValueError, RecursionError, TypeError)
  L51: return '?'
```

### `pypacker_v4_1.py::function_signature`
```text
L55: args = node.args
L56: pos = args.posonlyargs + args.args
L57: defaults = [None] * (len(pos) - len(args.defaults)) + args.defaults
L58: items = []
L59: FOR (i, (arg, default)) IN enumerate(zip(pos, defaults))
  L60: text = arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')
  L61: IF default is not None
    L62: text += '=' + unparse(default)
  L63: items.append(text)
  L64: IF args.posonlyargs and i + 1 == len(args.posonlyargs)
    L65: items.append('/')
L66: IF args.vararg
  L67: items.append('*' + args.vararg.arg + (': ' + unparse(args.vararg.annotation) if args.vararg.annotation else ''))
L66: ELSE
  L68: IF args.kwonlyargs
    L69: items.append('*')
L70: FOR (arg, default) IN zip(args.kwonlyargs, args.kw_defaults)
  L71: text = arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')
  L72: IF default is not None
    L73: text += '=' + unparse(default)
  L74: items.append(text)
L75: IF args.kwarg
  L76: items.append('**' + args.kwarg.arg + (': ' + unparse(args.kwarg.annotation) if args.kwarg.annotation else ''))
L77: heading = ('async ' if isinstance(node, ast.AsyncFunctionDef) else '') + 'def ' + node.name
L78: return heading + '(' + ', '.join(items) + ')' + (' -> ' + unparse(node.returns) if node.returns else '')
```

### `pypacker_v4_1.py::DefinitionVisitor.__init__`
```text
L83: self.scope = []
L84: self.items = []
```

### `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`
```text
L87: full = '.'.join(self.scope + [node.name])
L88: self.items.append((node.lineno, 'class ' + full + '(' + ', '.join((unparse(x) for x in node.bases)) + ')'))
L89: self.scope.append(node.name)
L90: self.generic_visit(node)
L91: self.scope.pop()
```

### `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`
```text
L94: self.function(node)
```

### `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`
```text
L97: self.function(node)
```

### `pypacker_v4_1.py::DefinitionVisitor.function`
```text
L100: full = '.'.join(self.scope + [node.name])
L101: self.items.append((node.lineno, function_signature(node) + ('  [' + full + ']' if self.scope else '')))
L102: self.scope.append(node.name)
L103: self.generic_visit(node)
L104: self.scope.pop()
```

### `pypacker_v4_1.py::analyze`
```text
L108: info = {'path': path, 'source': '', 'classes': [], 'imports': [], 'error': None}
L109: TRY (exception propagation not analyzed)
  L110: WITH tokenize.open(path)
    L111: info['source'] = fp.read()
  L112: tree = ast.parse(info['source'], filename=str(path))
  L113: collector = DefinitionVisitor()
  L114: collector.visit(tree)
  L115: info['classes'] = sorted(collector.items)
  L116: FOR node IN ast.walk(tree)
    L117: IF isinstance(node, ast.Import)
      L118: FOR a IN node.names
        L119: statement = 'import ' + a.name + (' as ' + a.asname if a.asname else '')
        L120: info['imports'].append((node.lineno, statement, a.name, (), 0))
    L117: ELSE
      L121: IF isinstance(node, ast.ImportFrom)
        L122: base = '.' * node.level + (node.module or '')
        L123: statement = 'from ' + base + ' import ' + ', '.join((a.name + (' as ' + a.asname if a.asname else '') for a in node.names))
        L125: info['imports'].append((node.lineno, statement, node.module or '', tuple((a.name for a in node.names)), node.level))
  L127: info['imports'].sort()
L128: EXCEPT (OSError, UnicodeError, SyntaxError, ValueError)
  L129: info['error'] = type(exc).__name__ + ': ' + str(exc)
L130: return info
```

### `pypacker_v4_1.py::dependencies`
```text
L134: 'Resolve static local imports without spurious parent __init__ dependencies.'
L135: parts = list(info['path'].relative_to(root).with_suffix('').parts)
L136: parts.pop()
L137: packages = [parts]
L138: IF parts and parts[0] == 'src'
  L139: packages.append(parts[1:])
L140: hits = defaultdict(list)
L141: FOR (line, statement, mod, names, level) IN info['imports']
  L142: candidates = []
  L143: IF level
    L144: FOR pkg IN packages
      L145: IF level > len(pkg)
        L146: continue
      L147: base = '.'.join(pkg[:len(pkg) - level + 1] + ([mod] if mod else []))
      L148: candidates.append(base)
      L149: candidates.extend((base + '.' + n if base else n for n in names if n != '*'))
  L143: ELSE
    L151: candidates.append(mod)
    L152: IF names
      L153: candidates.extend((mod + '.' + n for n in names if n != '*'))
  L154: targets = set()
  L155: FOR candidate IN candidates
    L156: exact = aliases.get(candidate, set())
    L157: IF exact
      L158: targets.update(exact)
    L157: ELSE
      L159: IF not names and (not level)
        L161: ancestor = candidate.rpartition('.')[0]
        L162: IF ancestor
          L163: targets.update(aliases.get(ancestor, set()))
  L164: targets.discard(info['path'])
  L165: FOR target IN targets
    L166: hits[target].append((line, statement))
L167: return hits
```

### `pypacker_v4_1.py::build_aliases`
```text
L171: 'Detect an import prefix (e.g. `lognet`) even if repository folder is `git_lognet`.'
L172: aliases = defaultdict(set)
L173: raw = defaultdict(set)
L174: FOR path IN known
  L175: FOR name IN name_for(path, root)
    L176: raw[name].add(path)
    L177: aliases[name].add(path)
L178: top_candidates = set()
L179: FOR info IN inspected
  L180: FOR (_line, _stmt, mod, _names, level) IN info['imports']
    L181: IF not level and '.' in mod
      L182: prefix, suffix = mod.split('.', 1)
      L183: IF prefix != 'src' and suffix in raw
        L184: top_candidates.add(prefix)
L185: FOR prefix IN top_candidates
  L186: FOR (name, paths) IN raw.items()
    L187: aliases[prefix + '.' + name].update(paths)
L188: return aliases
```

### `pypacker_v4_1.py::estimate_tokens`
```text
L192: 'Rough budget ONLY, not a model-specific tokenizer.'
L193: return max(1, (len(text) + 2) // 3)
```

### `pypacker_v4_1.py::plan_parts`
```text
L197: 'Keep folders together when possible; use import affinity to choose a bin.'
L198: root = Path(root).resolve()
L199: selected = sorted(set(selected))
L200: infos = [analyze(p) for p in selected]
L201: alias = build_aliases(root, known, infos)
L202: graph = {d['path']: set(dependencies(d, root, alias)) & set(selected) for d in infos}
L203: costs = {d['path']: estimate_tokens(d['source']) + 80 for d in infos}
L204: extra = set(sections or ()) & {'callgraph', 'reverse', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'}
L205: IF extra
  L206: analysis = analyze_project(root, selected)
  L207: FOR path IN selected
    L208: relpath = path.relative_to(root).as_posix()
    L209: costs[path] += estimate_tokens(render_analysis(analysis, extra, {relpath}))
L210: groups = defaultdict(list)
L211: FOR p IN selected
  L212: parts = p.relative_to(root).parts
  L213: groups[parts[0] if len(parts) > 1 else '(root)'].append(p)
L214: units = []
L215: FOR (folder, paths) IN groups.items()
  L216: IF sum((costs[p] for p in paths)) <= budget
    L217: units.append(paths)
  L216: ELSE
    L220: units.extend([[p] for p in paths])
L221: units.sort(key=lambda unit: -sum((costs[x] for x in unit)))
L222: bins = []
L223: FOR unit IN units
  L224: weight = sum((costs[x] for x in unit))
  L225: fits = []
  L226: FOR (j, b) IN enumerate(bins)
    L227: IF b['weight'] + weight <= budget
      L228: edges = sum((len(graph.get(p, set()) & set(b['paths'])) for p in unit))
      L229: edges += sum((len(graph.get(p, set()) & set(unit)) for p in b['paths']))
      L230: fits.append((edges, b['weight'], j))
  L231: IF fits
    L232: index = max(fits)[2]
    L233: bins[index]['paths'].extend(unit)
    L234: bins[index]['weight'] += weight
  L231: ELSE
    L236: bins.append({'paths': list(unit), 'weight': weight})
L237: FOR b IN bins
  L238: b['paths'].sort()
  L239: b['oversize'] = b['weight'] > budget
L240: return bins
```

### `pypacker_v4_1.py::export_structured`
```text
L244: 'Produce index + per-part MD. Return written paths.'
L245: dest = Path(dest)
L246: dest.mkdir(parents=True, exist_ok=True)
L247: prefix = root.name + '_bundle'
L248: plans = plan_parts(root, selected, known, budget, sections)
L249: index_sections = set(sections) - {'source', 'summary', 'execution', 'dataflow'}
L250: IF not index_sections
  L251: index_sections = {'overview', 'files', 'dependencies'}
L252: index_text = make_markdown(root, selected, known, index_sections)
L253: index_text += '\n## 分割ファイル案内\n\n'
L254: written = []
L255: IF 'source' in sections or set(sections) & {'summary', 'execution', 'dataflow'}
  L256: FOR (no, part) IN enumerate(plans, 1)
    L257: filename = f'{prefix}_part{no:02d}.md'
    L258: index_text += f'- `{filename}`: {len(part['paths'])}ファイル、推定{part['weight']:,}トークン'
    L259: IF part['oversize']
      L260: index_text += ' **予算超過: 単一ファイルが大きいため**'
    L261: index_text += '\n'
    L262: part_text = '# 分割ソース ' + str(no) + '/' + str(len(plans)) + '\n\n'
    L263: part_text += '全体構造は `' + prefix + '_INDEX.md` を参照してください。\n\n'
    L264: part_text += make_markdown(root, part['paths'], known, set(sections) & {'source', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'})
    L265: output = dest / filename
    L266: output.write_text(part_text, encoding='utf-8')
    L267: written.append(output)
L255: ELSE
  L269: index_text += '- ソースコード全文が解除されているため、INDEXのみを生成しました。\n'
L270: index = dest / (prefix + '_INDEX.md')
L271: index.write_text(index_text, encoding='utf-8')
L272: return ([index] + written, plans)
```

### `pypacker_v4_1.py::make_markdown`
```text
L276: 'Build one Markdown. sections is a set of keys in SECTIONS.'
L277: chosen = set(sections if sections is not None else (k for k, _ in SECTIONS))
L278: root = Path(root).resolve()
L279: selected = sorted({Path(x).resolve() for x in selected})
L280: known = sorted({Path(x).resolve() for x in known})
L281: IF not selected or not chosen
  L282: raise ValueError('ファイルと収録内容をそれぞれ1つ以上選択してください。')
L283: IF any((not p.is_file() or not p.is_relative_to(root) for p in selected))
  L284: raise ValueError('選択ファイルが存在しないかルート外です。')
L285: details = [analyze(path) for path in selected]
L286: rel = lambda p: p.relative_to(root).as_posix()
L287: out = ['# Python Project Source Bundle', '', '> Python ASTを用いた静的解析です。コードの実行はしていません。', '> 依存関係はimportからの推定です。呼び出し関係は静的に解決可能な範囲で表示します。', '']
L290: IF 'overview' in chosen
  L291: out += ['## 概要', '', '- 生成日時: ' + datetime.now().astimezone().isoformat(timespec='seconds'), '- ルートフォルダ: `' + root.name + '`', '- 収録Pythonファイル数: ' + str(len(selected)), '- 収録ソース文字数: ' + format(sum((len(d['source']) for d in details)), ','), '']
L296: IF 'files' in chosen
  L297: out += ['## ファイル一覧', '']
  L298: out += ['- `' + rel(d['path']) + '`' for d in details]
  L299: out.append('')
L300: IF 'dependencies' in chosen
  L301: aliases = build_aliases(root, known, details)
  L302: out += ['## ファイル間の依存関係（importに基づく推定）', '']
  L303: FOR d IN details
    L304: out.append('### `' + rel(d['path']) + '`')
    L305: deps = dependencies(d, root, aliases)
    L306: IF not deps
      L307: out.append('- プロジェクト内の依存先は検出されませんでした。')
    L308: FOR dest IN sorted(deps)
      L309: hint = '（本文未収録）' if dest not in selected else ''
      L310: why = '; '.join(('L' + str(line) + ': `' + stmt + '`' for line, stmt in deps[dest]))
      L311: out.append('- → `' + rel(dest) + '` ' + hint + ' ' + why)
    L312: out.append('')
L313: IF 'definitions' in chosen
  L314: out += ['## クラス・関数・import一覧', '']
  L315: FOR d IN details
    L316: out.append('### `' + rel(d['path']) + '`')
    L317: IF d['error']
      L318: out.append('- **解析の注意:** ' + d['error'])
    L319: out.append('**定義**')
    L320: out += ['- L' + str(line) + ': `' + text + '`' for line, text in d['classes']] or ['- なし']
    L321: out.append('**import**')
    L322: out += ['- L' + str(line) + ': `' + stmt + '`' for line, stmt, _, _, _ in d['imports']] or ['- なし']
    L323: out.append('')
L324: analysis_sections = chosen & {'callgraph', 'reverse', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'}
L325: IF analysis_sections
  L326: project = analyze_project(root, selected)
  L327: out.append(render_analysis(project, analysis_sections))
L328: IF 'source' in chosen
  L329: out += ['## ソースコード全文', '']
  L330: FOR d IN details
    L331: name = rel(d['path'])
    L332: fence = '`' * max(3, max((len(x) for x in re.findall('`+', d['source'])), default=0) + 1)
    L333: out += ['### `' + name + '`', '', '**FILE START: `' + name + '`**', '', fence + 'python', d['source'].rstrip('\n'), fence, '', '**FILE END: `' + name + '`**', '']
L336: return '\n'.join(out) + '\n'
```

### `pypacker_v4_1.py::Application.__init__`
```text
L341: super().__init__()
L342: self.title('PyProject Markdown Packer v4.1')
L343: self.geometry('1120x820')
L344: self.minsize(720, 530)
L345: self.root_folder = None
L346: self.files = []
L347: self.checked = {}
L348: self.node_path = {}
L349: self.folder_nodes = set()
L350: self.file_nodes = {}
L351: self.section_vars = {key: tk.BooleanVar(value=key != 'detail') for key, _ in SECTIONS}
L352: self.build()
```

### `pypacker_v4_1.py::Application.build`
```text
L355: layout = ttk.Frame(self, padding=12)
L356: layout.pack(fill='both', expand=True)
L357: ttk.Label(layout, text='Pythonプロジェクト → Markdown', font=('', 16, 'bold')).pack(anchor='w')
L358: row = ttk.Frame(layout)
L359: row.pack(fill='x', pady=(10, 4))
L360: ttk.Button(row, text='フォルダを選択', command=self.choose_folder).pack(side='left', padx=(0, 8))
L361: ttk.Button(row, text='Pythonファイルを選択（複数可）', command=self.choose_files).pack(side='left')
L362: self.location = tk.StringVar(value='対象が未選択です。')
L363: ttk.Label(layout, textvariable=self.location, wraplength=960).pack(anchor='w', pady=3)
L364: options = ttk.LabelFrame(layout, text='Markdownに収録する内容')
L365: options.pack(fill='x', pady=(10, 8))
L366: FOR (i, (key, label)) IN enumerate(SECTIONS)
  L367: ttk.Checkbutton(options, text=label, variable=self.section_vars[key], command=self.refresh_status).grid(row=i // 3, column=i % 3, sticky='w', padx=14, pady=5)
L370: split_row = ttk.Frame(layout)
L371: split_row.pack(fill='x', pady=(1, 7))
L372: ttk.Label(split_row, text='構造分割のトークン予算（概算）:').pack(side='left')
L373: self.token_budget = tk.StringVar(value='16000')
L374: ttk.Entry(split_row, width=9, textvariable=self.token_budget).pack(side='left', padx=(5, 12))
L375: ttk.Button(split_row, text='分割を提案', command=self.preview_split).pack(side='left')
L376: ttk.Button(split_row, text='構造分割で出力…', command=self.export_split).pack(side='left', padx=8)
L377: controls = ttk.Frame(layout)
L378: controls.pack(fill='x', pady=(5, 4))
L379: ttk.Label(controls, text='収録するPythonファイル（フォルダ単位でも切替可能）').pack(side='left')
L380: ttk.Button(controls, text='全選択', command=lambda: self.set_all(True)).pack(side='right')
L381: ttk.Button(controls, text='全解除', command=lambda: self.set_all(False)).pack(side='right', padx=5)
L382: pane = ttk.Frame(layout)
L383: pane.pack(fill='both', expand=True)
L384: self.tree = ttk.Treeview(pane, columns=('size',), show='tree headings', selectmode='extended')
L385: self.tree.heading('#0', text='プロジェクト / フォルダ / ファイル')
L386: self.tree.heading('size', text='サイズ (KB)')
L387: self.tree.column('#0', minwidth=330, width=730, stretch=True)
L388: self.tree.column('size', minwidth=90, width=100, anchor='e', stretch=False)
L389: scroll = ttk.Scrollbar(pane, command=self.tree.yview)
L390: self.tree.configure(yscrollcommand=scroll.set)
L391: self.tree.pack(side='left', fill='both', expand=True)
L392: scroll.pack(side='right', fill='y')
L393: self.tree.bind('<ButtonRelease-1>', self.on_click)
L394: self.tree.bind('<space>', self.on_space)
L395: bottom = ttk.Frame(layout)
L396: bottom.pack(fill='x', pady=(10, 0))
L397: self.status = tk.StringVar(value='対象を指定してください。')
L398: ttk.Label(bottom, textvariable=self.status).pack(side='left')
L399: ttk.Button(bottom, text='Markdownを書き出す…', command=self.export).pack(side='right')
L400: ttk.Label(layout, text='注意: ソース内の秘密情報を共有前に確認してください。', foreground='#915000').pack(anchor='w', pady=(9, 0))
```

### `pypacker_v4_1.py::Application.choose_folder`
```text
L404: folder = filedialog.askdirectory(parent=self, title='Pythonプロジェクトを選択')
L405: IF folder
  L406: root = Path(folder).resolve()
  L407: self.load(root, discover(root))
```

### `pypacker_v4_1.py::Application.choose_files`
```text
L410: names = filedialog.askopenfilenames(parent=self, title='Pythonファイルを選択', filetypes=[('Pythonファイル', '*.py')])
L412: IF not names
  L413: return
L414: files = [Path(n).resolve() for n in names]
L415: TRY (exception propagation not analyzed)
  L416: root = Path(os.path.commonpath([str(p.parent) for p in files]))
L417: EXCEPT ValueError
  L418: messagebox.showerror('エラー', '異なるドライブ間のファイルはまとめられません。')
  L419: return
L420: self.load(root, files)
```

### `pypacker_v4_1.py::Application.load`
```text
L423: self.root_folder = root
L424: self.files = sorted(set(files))
L425: self.checked = {p: True for p in self.files}
L426: self.node_path.clear()
L427: self.folder_nodes.clear()
L428: self.file_nodes.clear()
L429: self.tree.delete(*self.tree.get_children())
L431: root_id = 'folder:root'
L432: self.node_path[root_id] = root
L433: self.folder_nodes.add(root_id)
L434: self.tree.insert('', 'end', iid=root_id, text='☑  ' + root.name + '/', open=True)
L435: dir_ids = {(): root_id}
L436: FOR (index, path) IN enumerate(self.files)
  L437: parts = path.relative_to(root).parts
  L438: parent = root_id
  L439: FOR j IN range(len(parts) - 1)
    L440: key = parts[:j + 1]
    L441: iid = dir_ids.get(key)
    L442: IF iid is None
      L443: iid = 'folder:' + str(len(dir_ids))
      L444: dir_ids[key] = iid
      L445: self.folder_nodes.add(iid)
      L446: self.node_path[iid] = root.joinpath(*key)
      L447: self.tree.insert(parent, 'end', iid=iid, text='☑  ' + parts[j] + '/', open=True)
    L448: parent = iid
  L449: iid = 'file:' + str(index)
  L450: self.file_nodes[path] = iid
  L451: self.node_path[iid] = path
  L452: TRY (exception propagation not analyzed)
    L453: size = f'{path.stat().st_size / 1024:,.1f}'
  L454: EXCEPT OSError
    L455: size = '?'
  L456: self.tree.insert(parent, 'end', iid=iid, text='☑  ' + path.name, values=(size,))
L457: self.location.set('ルート: ' + str(root))
L458: self.refresh_status()
```

### `pypacker_v4_1.py::Application.descendant_files`
```text
L461: IF iid not in self.folder_nodes
  L462: return [self.node_path[iid]]
L463: result = []
L464: FOR child IN self.tree.get_children(iid)
  L465: result.extend(self.descendant_files(child))
L466: return result
```

### `pypacker_v4_1.py::Application.redraw`
```text
L469: FOR (iid, path) IN self.node_path.items()
  L470: IF iid in self.folder_nodes
    L471: descendants = self.descendant_files(iid)
    L472: count = sum((self.checked.get(p, False) for p in descendants))
    L473: marker = '☑' if count == len(descendants) and descendants else '☐' if count == 0 else '◩'
    L474: name = (self.root_folder.name if iid == 'folder:root' else path.name) + '/'
  L470: ELSE
    L476: marker = '☑' if self.checked[path] else '☐'
    L477: name = path.name
  L478: self.tree.item(iid, text=f'{marker}  {name}')
L479: self.refresh_status()
```

### `pypacker_v4_1.py::Application.toggle`
```text
L482: paths = self.descendant_files(iid)
L483: target = not all((self.checked[p] for p in paths))
L484: FOR p IN paths
  L485: self.checked[p] = target
L486: self.redraw()
```

### `pypacker_v4_1.py::Application.on_click`
```text
L489: iid = self.tree.identify_row(event.y)
L490: IF not iid or iid not in self.node_path
  L491: return
L492: IF self.tree.identify_region(event.x, event.y) != 'tree'
  L493: return
L494: IF 'indicator' in self.tree.identify_element(event.x, event.y).lower()
  L495: return
L496: self.toggle(iid)
```

### `pypacker_v4_1.py::Application.on_space`
```text
L499: ids = self.tree.selection()
L500: seen = set()
L501: FOR iid IN ids
  L502: FOR path IN self.descendant_files(iid)
    L503: IF path not in seen
      L504: self.checked[path] = not self.checked[path]
      L505: seen.add(path)
L506: self.redraw()
L507: return 'break'
```

### `pypacker_v4_1.py::Application.set_all`
```text
L510: FOR p IN self.checked
  L511: self.checked[p] = flag
L512: self.redraw()
```

### `pypacker_v4_1.py::Application.refresh_status`
```text
L515: n = sum(self.checked.values())
L516: sections = sum((v.get() for v in self.section_vars.values()))
L517: self.status.set(f'選択 {n}/{len(self.files)} ファイル、収録内容 {sections}/{len(SECTIONS)} 項目')
```

### `pypacker_v4_1.py::Application.selected_and_budget`
```text
L520: IF self.root_folder is None
  L521: messagebox.showwarning('未選択', 'プロジェクトを先に指定してください。')
  L522: return None
L523: TRY (exception propagation not analyzed)
  L524: budget = int(self.token_budget.get().strip())
  L525: IF not 1000 <= budget <= 2000000
    L526: raise ValueError
L527: EXCEPT ValueError
  L528: messagebox.showerror('入力エラー', 'トークン予算は1000～2000000の整数を指定してください。')
  L529: return None
L530: selected = [p for p in self.files if self.checked[p]]
L531: IF not selected
  L532: messagebox.showwarning('未選択', '１つ以上のPythonファイルを選択してください。')
  L533: return None
L534: return (selected, budget)
```

### `pypacker_v4_1.py::Application.preview_split`
```text
L537: args = self.selected_and_budget()
L538: IF args is None
  L539: return
L540: selected, budget = args
L541: plans = plan_parts(self.root_folder, selected, self.files, budget, {k for k, v in self.section_vars.items() if v.get()})
L542: lines = [f'提案: {len(plans)}分割（目標: {budget:,}トークン/分割）', '※ 推定値であり、Copilotの上限を示しません。', '']
L544: FOR (i, part) IN enumerate(plans, 1)
  L545: folders = sorted({p.relative_to(self.root_folder).parts[0] for p in part['paths']})
  L546: warning = '【予算超過】' if part['oversize'] else ''
  L547: lines.append(f'Part {i}: {part['weight']:,}トークン / {len(part['paths'])}ファイル {warning}')
  L548: lines.append('  ' + ', '.join(folders))
L549: messagebox.showinfo('構造分割の提案', '\n'.join(lines))
```

### `pypacker_v4_1.py::Application.export_split`
```text
L552: args = self.selected_and_budget()
L553: IF args is None
  L554: return
L555: selected, budget = args
L556: sections = {key for key, var in self.section_vars.items() if var.get()}
L557: IF not sections
  L558: messagebox.showwarning('未選択', '収録内容を1つ以上指定してください。')
  L559: return
L560: folder = filedialog.askdirectory(parent=self, title='分割Markdownの保存フォルダ')
L561: IF not folder
  L562: return
L563: TRY (exception propagation not analyzed)
  L564: written, plans = export_structured(self.root_folder, selected, self.files, sections, folder, budget)
L566: EXCEPT Exception
  L567: messagebox.showerror('出力失敗', str(exc))
  L568: return
L569: messagebox.showinfo('完了', f'{len(written)}個のMarkdownを保存しました。\nINDEX: {written[0]}\n分割数: {len(plans)}')
```

### `pypacker_v4_1.py::Application.export`
```text
L573: IF not self.root_folder
  L574: messagebox.showwarning('未選択', '最初にフォルダまたはファイルを選択してください。')
  L575: return
L576: selected = [p for p in self.files if self.checked[p]]
L577: sections = {key for key, var in self.section_vars.items() if var.get()}
L578: IF not selected or not sections
  L579: messagebox.showwarning('未選択', '収録するファイルと内容をそれぞれ選択してください。')
  L580: return
L581: target = filedialog.asksaveasfilename(parent=self, title='Markdownを保存', defaultextension='.md', initialfile=self.root_folder.name + '_source_bundle.md', filetypes=[('Markdown', '*.md')])
L584: IF not target
  L585: return
L586: TRY (exception propagation not analyzed)
  L587: IF Path(target).suffix.lower() != '.md'
    L588: raise ValueError('出力先は .md ファイルにしてください。')
  L589: text = make_markdown(self.root_folder, selected, self.files, sections)
  L590: Path(target).write_text(text, encoding='utf-8')
L591: EXCEPT Exception
  L592: messagebox.showerror('書き出し失敗', str(exc))
  L593: return
L594: messagebox.showinfo('完了', f'Markdownを出力しました。\n{target}\n{len(selected)}ファイル / {len(text):,}文字')
```

## Simple DFG

> 局所的な代入・返却のみ。副作用と分岐をまたぐ定義元は未解析です。

### `packer_v4_1_analysis.py::text`
- Input: `node`
- L12: `ast.unparse(node)` → `return` [conditional]
- L14: `'?'` → `return` [conditional]

### `packer_v4_1_analysis.py::Outline.__init__`
- Input: `self`
- L53: `[]` → `self.lines`
- L54: `[]` → `self.flows`
- L55: `[]` → `self.returns`

### `packer_v4_1_analysis.py::Outline.add`
- Input: `self`
- Input: `node`
- Input: `depth`
- Input: `label`
- 代入・returnなし

### `packer_v4_1_analysis.py::Outline.block`
- Input: `self`
- Input: `statements`
- Input: `depth`
- Input: `conditional`
- L72: `'WHILE ' + text(node.test) if isinstance(node, ast.While) else 'FOR ' + text(node.target) + ' IN ' + text(node.iter)` → `header` [conditional]
- L100: `', '.join((text(t) for t in node.targets)) if isinstance(node, ast.Assign) else text(node.target)` → `target` [conditional]
- L101: `getattr(node, 'value', None)` → `value` [conditional]
- L105: `text(node.value) if node.value else 'None'` → `value` [conditional]

### `packer_v4_1_analysis.py::Calls.__init__`
- Input: `self`
- L112: `[]` → `self.calls`

### `packer_v4_1_analysis.py::Calls.visit_Call`
- Input: `self`
- Input: `node`
- 代入・returnなし

### `packer_v4_1_analysis.py::Calls.visit_FunctionDef`
- Input: `self`
- Input: `node`
- L117: `None` → `return`

### `packer_v4_1_analysis.py::Calls.visit_ClassDef`
- Input: `self`
- Input: `node`
- L120: `None` → `return`

### `packer_v4_1_analysis.py::Calls.visit_Lambda`
- Input: `self`
- Input: `node`
- L122: `None` → `return`

### `packer_v4_1_analysis.py::analyze_project`
- Input: `root`
- Input: `selected`
- L126: `Path(root).resolve()` → `root`
- L127: `ProjectAnalysis()` → `result`
- L128: `{}` → `modules`
- L129: `{}` → `trees`
- L130: `{}` → `imports`
- L132: `path.relative_to(root).as_posix()` → `rel` [conditional]
- L133: `'.'.join(Path(rel).with_suffix('').parts)` → `mod` [conditional]
- L135: `mod[:-9]` → `mod` [conditional]
- L136: `rel` → `modules[mod]` [conditional]
- L141: `ast.parse(fp.read(), filename=rel)` → `tree` [conditional]
- L142: `tree` → `trees[rel]` [conditional]
- L144: `f'{type(exc).__name__}: {exc}'` → `result.errors[rel]` [conditional]
- L146: `{}` → `bindings` [conditional]
- L150: `a.name if a.asname else a.name.split('.')[0]` → `bindings[a.asname or a.name.split('.')[0]]` [conditional]
- L152: `mod if path.name == '__init__.py' else mod.rpartition('.')[0]` → `package` [conditional]
- L153: `package.split('.') if package else []` → `bits` [conditional]
- L154: `'.'.join(bits[:len(bits) - node.level + 1] + ([node.module] if node.module else [])) if node.level else node.module or ''` → `base` [conditional]
- L156: `base + '.' + a.name if base else a.name` → `bindings[a.asname or a.name]` [conditional]
- L157: `bindings` → `imports[rel]` [conditional]
- L176: `defaultdict(set)` → `by_name`
- L178: `next((m for m, r in modules.items() if r == fn.file), '')` → `mod` [conditional]
- L182: `Calls()` → `visitor` [conditional]
- L186: `text(node.func)` → `expr` [conditional]
- L187: `CallInfo(fid, expr, fn.file, node.lineno, node.col_offset, order)` → `call` [conditional]
- L188: `set()` → `candidates` [conditional]
- L189: `imports.get(fn.file, {})` → `bindings` [conditional]
- L191: `node.func.id` → `name` [conditional]
- L192: `by_name.get((fn.file, name), set())` → `candidates` [conditional]
- L193: `bindings.get(name)` → `imported` [conditional]
- L195: `imported.rpartition('.')` → `(module, _, member)` [conditional]
- L196: `by_name.get((module, member), set())` → `candidates` [conditional]
- L198: `'external'` → `call.resolution` [conditional]
- L200: `'external'` → `call.resolution` [conditional]
- L202: `node.func.value` → `base` [conditional]
- L205: `fn.name.rsplit('.', 1)[0]` → `cls` [conditional]
- L206: `by_name.get((fn.file, cls + '.' + node.func.attr), set())` → `candidates` [conditional]
- L208: `bindings.get(base.id, base.id)` → `module` [conditional]
- L209: `by_name.get((module, node.func.attr), set())` → `candidates` [conditional]
- L211: `'external'` → `call.resolution` [conditional]
- L213: `set(dir(builtins))` → `builtin_names` [conditional]
- L214: `{'append', 'extend', 'insert', 'pop', 'clear', 'remove', 'get', 'setdefault', 'update', 'items', 'keys', 'values', 'add', 'discard', 'sort', 'copy', 'split', 'rsplit', 'join', 'strip', 'rstrip', 'lstrip', 'startswith', 'endswith', 'lower', 'upper', 'replace', 'format', 'read', 'write', 'close', 'resolve', 'relative_to', 'as_posix', 'with_suffix', 'is_file', 'mkdir', 'write_text', 'stat', 'bind', 'pack', 'grid'}` → `routine_methods` [conditional]
- L224: `'external'` → `call.resolution` [conditional]
- L225: `'Python builtin'` → `call.reason` [conditional]
- L230: `'unresolved'` → `call.resolution` [conditional]
- L233: `'external'` → `call.resolution` [conditional]
- L234: `'local class construction (method dispatch not analyzed)'` → `call.reason` [conditional]
- L237: `'external'` → `call.resolution` [conditional]
- L238: `'common method; receiver type not analyzed'` → `call.reason` [conditional]
- L240: `'unresolved'` → `call.resolution` [conditional]
- L241: `'dynamic operation (not statically analyzed)'` → `call.reason` [conditional]
- L243: `next(iter(candidates))` → `call.callee` [conditional]
- L244: `'resolved'` → `call.resolution` [conditional]
- L246: `'ambiguous'` → `call.resolution` [conditional]
- L247: `'multiple candidate definitions'` → `call.reason` [conditional]
- L249: `'dynamic or indirect call; target not proven'` → `call.reason` [conditional]
- L252: `result` → `return`

### `packer_v4_1_analysis.py::render_analysis`
- Input: `result`
- Input: `sections`
- Input: `files`
- L258: `set(files) if files is not None else None` → `files`
- L259: `[f for f in result.functions.values() if files is None or f.file in files]` → `funcs`
- L260: `[c for c in result.calls if files is None or c.file in files]` → `calls`
- L261: `'detail' in sections` → `detail`
- L262: `defaultdict(list)` → `reverse`
- L281: `[]` → `out`
- L283: `['## Call Graph', '', '> 通常表示はプロジェクト内で解決できた呼び出しのみ。実行順序は保証しません。', '']` → `out` [conditional]
- L286: `f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']` → `visible` [conditional]
- L290: `[f'- L{c.line}:{c.column} [{c.order}] `{c.expression}()` → `{c.callee or c.resolution}` ({c.resolution})' for c in visible] or ['- 呼び出しなし']` → `out` [conditional]
- L295: `['## Reverse Call Graph', '']` → `out` [conditional]
- L297: `reverse[f.id]` → `refs` [conditional]
- L301: `['- ' + x for x in grouped(refs, lambda c: c.caller)] or ['- 呼び出し元なし']` → `out` [conditional]
- L304: `['## Function Summary', '']` → `out` [conditional]
- L306: `[f'### `{f.id}`', f'- Location: `{f.file}:{f.line}`', '- Inputs: ' + (', '.join(('`' + p + '`' for p in f.params)) or '(なし)'), '- Processing:']` → `out` [conditional]
- L309: `['  - ' + x.strip() for x in f.outline[:15]] or ['  - (なし)']` → `out` [conditional]
- L312: `f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']` → `relevant` [conditional]
- L313: `['- Output: ' + (', '.join(('`' + r + '`' for r in f.returns)) or '(明示的returnなし)'), '- Calls: ' + (', '.join(grouped(relevant, lambda c: c.callee or c.expression)) or '(なし)'), '- Called by: ' + (', '.join(grouped(reverse[f.id], lambda c: c.caller)) or '(解析対象内になし)'), '']` → `out` [conditional]
- L317: `['## Execution Outline', '', '> 構文上の制御構造であり、実行トレースではありません。', '']` → `out` [conditional]
- L319: `[f'### `{f.id}`', '```text'] + (f.outline or ['(empty)']) + ['```', '']` → `out` [conditional]
- L321: `['## Simple DFG', '', '> 局所的な代入・返却のみ。副作用と分岐をまたぐ定義元は未解析です。', '']` → `out` [conditional]
- L324: `[f'- Input: `{p}`' for p in f.params]` → `out` [conditional]
- L325: `[f'- L{line}: `{src}` → `{dst}`' + (' [conditional]' if cond else '') for line, src, dst, cond in f.flows] or ['- 代入・returnなし']` → `out` [conditional]
- L329: `['## Unresolved References', '', '> 通常表示は動的操作・間接呼び出し・曖昧な候補のみ。未表示の呼び出しも内部には保持します。', '']` → `out` [conditional]
- L331: `[c for c in calls if c.resolution in ('unresolved', 'ambiguous')]` → `relevant` [conditional]
- L333: `[c for c in relevant if noteworthy(c)]` → `relevant` [conditional]
- L334: `[f'- `{c.caller}` L{c.line}: `{c.expression}()` [{c.resolution}] {c.reason}' for c in relevant] or ['- なし']` → `out` [conditional]
- L338: `['## 詳細呼び出し一覧', '', '> すべての呼び出し候補。externalは外部・一般的な操作を含みます。', '']` → `out` [conditional]
- L340: `[f'- `{c.caller}` L{c.line}: `{c.expression}()` → `{c.callee or c.resolution}` [{c.resolution}] {c.reason}' for c in calls] or ['- なし']` → `out` [conditional]
- L344: `['## 解析上の注意', ''] + [f'- `{p}`: {e}' for p, e in sorted(result.errors.items())] + ['']` → `out` [conditional]
- L345: `'\n'.join(out)` → `return`

### `packer_v4_1_analysis.py::render_analysis.grouped`
- Input: `items`
- Input: `key`
- L268: `Counter((key(c) for c in items))` → `counts`
- L269: `[f'`{name}`' + (f' ({n}箇所)' if n > 1 else '') for name, n in sorted(counts.items())]` → `return`

### `packer_v4_1_analysis.py::render_analysis.noteworthy`
- Input: `c`
- L273: `c.resolution == 'ambiguous' or (c.resolution == 'unresolved' and (c.expression in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__') or c.expression.startswith('getattr(') or ('.' not in c.expression and c.expression not in dir(builtins))))` → `return`

### `pypacker_v4_1.py::discover`
- Input: `folder`
- L28: `[]` → `found`
- L30: `sorted((x for x in dirs if x not in EXCLUDED and (not x.startswith('.')) and (not (Path(here) / x).is_symlink())))` → `dirs[:]` [conditional]
- L34: `sorted(found)` → `return`

### `pypacker_v4_1.py::name_for`
- Input: `path`
- Input: `root`
- L38: `list(path.relative_to(root).with_suffix('').parts)` → `bits`
- L41: `['.'.join(bits)] if bits else []` → `names`
- L44: `[n for n in names if n]` → `return`

### `pypacker_v4_1.py::unparse`
- Input: `node`
- L49: `ast.unparse(node)` → `return` [conditional]
- L51: `'?'` → `return` [conditional]

### `pypacker_v4_1.py::function_signature`
- Input: `node`
- L55: `node.args` → `args`
- L56: `args.posonlyargs + args.args` → `pos`
- L57: `[None] * (len(pos) - len(args.defaults)) + args.defaults` → `defaults`
- L58: `[]` → `items`
- L60: `arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')` → `text` [conditional]
- L62: `'=' + unparse(default)` → `text` [conditional]
- L71: `arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')` → `text` [conditional]
- L73: `'=' + unparse(default)` → `text` [conditional]
- L77: `('async ' if isinstance(node, ast.AsyncFunctionDef) else '') + 'def ' + node.name` → `heading`
- L78: `heading + '(' + ', '.join(items) + ')' + (' -> ' + unparse(node.returns) if node.returns else '')` → `return`

### `pypacker_v4_1.py::DefinitionVisitor.__init__`
- Input: `self`
- L83: `[]` → `self.scope`
- L84: `[]` → `self.items`

### `pypacker_v4_1.py::DefinitionVisitor.visit_ClassDef`
- Input: `self`
- Input: `node`
- L87: `'.'.join(self.scope + [node.name])` → `full`

### `pypacker_v4_1.py::DefinitionVisitor.visit_FunctionDef`
- Input: `self`
- Input: `node`
- 代入・returnなし

### `pypacker_v4_1.py::DefinitionVisitor.visit_AsyncFunctionDef`
- Input: `self`
- Input: `node`
- 代入・returnなし

### `pypacker_v4_1.py::DefinitionVisitor.function`
- Input: `self`
- Input: `node`
- L100: `'.'.join(self.scope + [node.name])` → `full`

### `pypacker_v4_1.py::analyze`
- Input: `path`
- L108: `{'path': path, 'source': '', 'classes': [], 'imports': [], 'error': None}` → `info`
- L111: `fp.read()` → `info['source']` [conditional]
- L112: `ast.parse(info['source'], filename=str(path))` → `tree` [conditional]
- L113: `DefinitionVisitor()` → `collector` [conditional]
- L115: `sorted(collector.items)` → `info['classes']` [conditional]
- L119: `'import ' + a.name + (' as ' + a.asname if a.asname else '')` → `statement` [conditional]
- L122: `'.' * node.level + (node.module or '')` → `base` [conditional]
- L123: `'from ' + base + ' import ' + ', '.join((a.name + (' as ' + a.asname if a.asname else '') for a in node.names))` → `statement` [conditional]
- L129: `type(exc).__name__ + ': ' + str(exc)` → `info['error']` [conditional]
- L130: `info` → `return`

### `pypacker_v4_1.py::dependencies`
- Input: `info`
- Input: `root`
- Input: `aliases`
- L135: `list(info['path'].relative_to(root).with_suffix('').parts)` → `parts`
- L137: `[parts]` → `packages`
- L140: `defaultdict(list)` → `hits`
- L142: `[]` → `candidates` [conditional]
- L147: `'.'.join(pkg[:len(pkg) - level + 1] + ([mod] if mod else []))` → `base` [conditional]
- L154: `set()` → `targets` [conditional]
- L156: `aliases.get(candidate, set())` → `exact` [conditional]
- L161: `candidate.rpartition('.')[0]` → `ancestor` [conditional]
- L167: `hits` → `return`

### `pypacker_v4_1.py::build_aliases`
- Input: `root`
- Input: `known`
- Input: `inspected`
- L172: `defaultdict(set)` → `aliases`
- L173: `defaultdict(set)` → `raw`
- L178: `set()` → `top_candidates`
- L182: `mod.split('.', 1)` → `(prefix, suffix)` [conditional]
- L188: `aliases` → `return`

### `pypacker_v4_1.py::estimate_tokens`
- Input: `text`
- L193: `max(1, (len(text) + 2) // 3)` → `return`

### `pypacker_v4_1.py::plan_parts`
- Input: `root`
- Input: `selected`
- Input: `known`
- Input: `budget`
- Input: `sections`
- L198: `Path(root).resolve()` → `root`
- L199: `sorted(set(selected))` → `selected`
- L200: `[analyze(p) for p in selected]` → `infos`
- L201: `build_aliases(root, known, infos)` → `alias`
- L202: `{d['path']: set(dependencies(d, root, alias)) & set(selected) for d in infos}` → `graph`
- L203: `{d['path']: estimate_tokens(d['source']) + 80 for d in infos}` → `costs`
- L204: `set(sections or ()) & {'callgraph', 'reverse', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'}` → `extra`
- L206: `analyze_project(root, selected)` → `analysis` [conditional]
- L208: `path.relative_to(root).as_posix()` → `relpath` [conditional]
- L209: `estimate_tokens(render_analysis(analysis, extra, {relpath}))` → `costs[path]` [conditional]
- L210: `defaultdict(list)` → `groups`
- L212: `p.relative_to(root).parts` → `parts` [conditional]
- L214: `[]` → `units`
- L222: `[]` → `bins`
- L224: `sum((costs[x] for x in unit))` → `weight` [conditional]
- L225: `[]` → `fits` [conditional]
- L228: `sum((len(graph.get(p, set()) & set(b['paths'])) for p in unit))` → `edges` [conditional]
- L229: `sum((len(graph.get(p, set()) & set(unit)) for p in b['paths']))` → `edges` [conditional]
- L232: `max(fits)[2]` → `index` [conditional]
- L234: `weight` → `bins[index]['weight']` [conditional]
- L239: `b['weight'] > budget` → `b['oversize']` [conditional]
- L240: `bins` → `return`

### `pypacker_v4_1.py::export_structured`
- Input: `root`
- Input: `selected`
- Input: `known`
- Input: `sections`
- Input: `dest`
- Input: `budget`
- L245: `Path(dest)` → `dest`
- L247: `root.name + '_bundle'` → `prefix`
- L248: `plan_parts(root, selected, known, budget, sections)` → `plans`
- L249: `set(sections) - {'source', 'summary', 'execution', 'dataflow'}` → `index_sections`
- L251: `{'overview', 'files', 'dependencies'}` → `index_sections` [conditional]
- L252: `make_markdown(root, selected, known, index_sections)` → `index_text`
- L253: `'\n## 分割ファイル案内\n\n'` → `index_text`
- L254: `[]` → `written`
- L257: `f'{prefix}_part{no:02d}.md'` → `filename` [conditional]
- L258: `f'- `{filename}`: {len(part['paths'])}ファイル、推定{part['weight']:,}トークン'` → `index_text` [conditional]
- L260: `' **予算超過: 単一ファイルが大きいため**'` → `index_text` [conditional]
- L261: `'\n'` → `index_text` [conditional]
- L262: `'# 分割ソース ' + str(no) + '/' + str(len(plans)) + '\n\n'` → `part_text` [conditional]
- L263: `'全体構造は `' + prefix + '_INDEX.md` を参照してください。\n\n'` → `part_text` [conditional]
- L264: `make_markdown(root, part['paths'], known, set(sections) & {'source', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'})` → `part_text` [conditional]
- L265: `dest / filename` → `output` [conditional]
- L269: `'- ソースコード全文が解除されているため、INDEXのみを生成しました。\n'` → `index_text` [conditional]
- L270: `dest / (prefix + '_INDEX.md')` → `index`
- L272: `([index] + written, plans)` → `return`

### `pypacker_v4_1.py::make_markdown`
- Input: `root`
- Input: `selected`
- Input: `known`
- Input: `sections`
- L277: `set(sections if sections is not None else (k for k, _ in SECTIONS))` → `chosen`
- L278: `Path(root).resolve()` → `root`
- L279: `sorted({Path(x).resolve() for x in selected})` → `selected`
- L280: `sorted({Path(x).resolve() for x in known})` → `known`
- L285: `[analyze(path) for path in selected]` → `details`
- L286: `lambda p: p.relative_to(root).as_posix()` → `rel`
- L287: `['# Python Project Source Bundle', '', '> Python ASTを用いた静的解析です。コードの実行はしていません。', '> 依存関係はimportからの推定です。呼び出し関係は静的に解決可能な範囲で表示します。', '']` → `out`
- L291: `['## 概要', '', '- 生成日時: ' + datetime.now().astimezone().isoformat(timespec='seconds'), '- ルートフォルダ: `' + root.name + '`', '- 収録Pythonファイル数: ' + str(len(selected)), '- 収録ソース文字数: ' + format(sum((len(d['source']) for d in details)), ','), '']` → `out` [conditional]
- L297: `['## ファイル一覧', '']` → `out` [conditional]
- L298: `['- `' + rel(d['path']) + '`' for d in details]` → `out` [conditional]
- L301: `build_aliases(root, known, details)` → `aliases` [conditional]
- L302: `['## ファイル間の依存関係（importに基づく推定）', '']` → `out` [conditional]
- L305: `dependencies(d, root, aliases)` → `deps` [conditional]
- L309: `'（本文未収録）' if dest not in selected else ''` → `hint` [conditional]
- L310: `'; '.join(('L' + str(line) + ': `' + stmt + '`' for line, stmt in deps[dest]))` → `why` [conditional]
- L314: `['## クラス・関数・import一覧', '']` → `out` [conditional]
- L320: `['- L' + str(line) + ': `' + text + '`' for line, text in d['classes']] or ['- なし']` → `out` [conditional]
- L322: `['- L' + str(line) + ': `' + stmt + '`' for line, stmt, _, _, _ in d['imports']] or ['- なし']` → `out` [conditional]
- L324: `chosen & {'callgraph', 'reverse', 'summary', 'execution', 'dataflow', 'unresolved', 'detail'}` → `analysis_sections`
- L326: `analyze_project(root, selected)` → `project` [conditional]
- L329: `['## ソースコード全文', '']` → `out` [conditional]
- L331: `rel(d['path'])` → `name` [conditional]
- L332: `'`' * max(3, max((len(x) for x in re.findall('`+', d['source'])), default=0) + 1)` → `fence` [conditional]
- L333: `['### `' + name + '`', '', '**FILE START: `' + name + '`**', '', fence + 'python', d['source'].rstrip('\n'), fence, '', '**FILE END: `' + name + '`**', '']` → `out` [conditional]
- L336: `'\n'.join(out) + '\n'` → `return`

### `pypacker_v4_1.py::Application.__init__`
- Input: `self`
- L345: `None` → `self.root_folder`
- L346: `[]` → `self.files`
- L347: `{}` → `self.checked`
- L348: `{}` → `self.node_path`
- L349: `set()` → `self.folder_nodes`
- L350: `{}` → `self.file_nodes`
- L351: `{key: tk.BooleanVar(value=key != 'detail') for key, _ in SECTIONS}` → `self.section_vars`

### `pypacker_v4_1.py::Application.build`
- Input: `self`
- L355: `ttk.Frame(self, padding=12)` → `layout`
- L358: `ttk.Frame(layout)` → `row`
- L362: `tk.StringVar(value='対象が未選択です。')` → `self.location`
- L364: `ttk.LabelFrame(layout, text='Markdownに収録する内容')` → `options`
- L370: `ttk.Frame(layout)` → `split_row`
- L373: `tk.StringVar(value='16000')` → `self.token_budget`
- L377: `ttk.Frame(layout)` → `controls`
- L382: `ttk.Frame(layout)` → `pane`
- L384: `ttk.Treeview(pane, columns=('size',), show='tree headings', selectmode='extended')` → `self.tree`
- L389: `ttk.Scrollbar(pane, command=self.tree.yview)` → `scroll`
- L395: `ttk.Frame(layout)` → `bottom`
- L397: `tk.StringVar(value='対象を指定してください。')` → `self.status`

### `pypacker_v4_1.py::Application.choose_folder`
- Input: `self`
- L404: `filedialog.askdirectory(parent=self, title='Pythonプロジェクトを選択')` → `folder`
- L406: `Path(folder).resolve()` → `root` [conditional]

### `pypacker_v4_1.py::Application.choose_files`
- Input: `self`
- L410: `filedialog.askopenfilenames(parent=self, title='Pythonファイルを選択', filetypes=[('Pythonファイル', '*.py')])` → `names`
- L413: `None` → `return` [conditional]
- L414: `[Path(n).resolve() for n in names]` → `files`
- L416: `Path(os.path.commonpath([str(p.parent) for p in files]))` → `root` [conditional]
- L419: `None` → `return` [conditional]

### `pypacker_v4_1.py::Application.load`
- Input: `self`
- Input: `root`
- Input: `files`
- L423: `root` → `self.root_folder`
- L424: `sorted(set(files))` → `self.files`
- L425: `{p: True for p in self.files}` → `self.checked`
- L431: `'folder:root'` → `root_id`
- L432: `root` → `self.node_path[root_id]`
- L435: `{(): root_id}` → `dir_ids`
- L437: `path.relative_to(root).parts` → `parts` [conditional]
- L438: `root_id` → `parent` [conditional]
- L440: `parts[:j + 1]` → `key` [conditional]
- L441: `dir_ids.get(key)` → `iid` [conditional]
- L443: `'folder:' + str(len(dir_ids))` → `iid` [conditional]
- L444: `iid` → `dir_ids[key]` [conditional]
- L446: `root.joinpath(*key)` → `self.node_path[iid]` [conditional]
- L448: `iid` → `parent` [conditional]
- L449: `'file:' + str(index)` → `iid` [conditional]
- L450: `iid` → `self.file_nodes[path]` [conditional]
- L451: `path` → `self.node_path[iid]` [conditional]
- L453: `f'{path.stat().st_size / 1024:,.1f}'` → `size` [conditional]
- L455: `'?'` → `size` [conditional]

### `pypacker_v4_1.py::Application.descendant_files`
- Input: `self`
- Input: `iid`
- L462: `[self.node_path[iid]]` → `return` [conditional]
- L463: `[]` → `result`
- L466: `result` → `return`

### `pypacker_v4_1.py::Application.redraw`
- Input: `self`
- L471: `self.descendant_files(iid)` → `descendants` [conditional]
- L472: `sum((self.checked.get(p, False) for p in descendants))` → `count` [conditional]
- L473: `'☑' if count == len(descendants) and descendants else '☐' if count == 0 else '◩'` → `marker` [conditional]
- L474: `(self.root_folder.name if iid == 'folder:root' else path.name) + '/'` → `name` [conditional]
- L476: `'☑' if self.checked[path] else '☐'` → `marker` [conditional]
- L477: `path.name` → `name` [conditional]

### `pypacker_v4_1.py::Application.toggle`
- Input: `self`
- Input: `iid`
- L482: `self.descendant_files(iid)` → `paths`
- L483: `not all((self.checked[p] for p in paths))` → `target`
- L485: `target` → `self.checked[p]` [conditional]

### `pypacker_v4_1.py::Application.on_click`
- Input: `self`
- Input: `event`
- L489: `self.tree.identify_row(event.y)` → `iid`
- L491: `None` → `return` [conditional]
- L493: `None` → `return` [conditional]
- L495: `None` → `return` [conditional]

### `pypacker_v4_1.py::Application.on_space`
- Input: `self`
- Input: `_event`
- L499: `self.tree.selection()` → `ids`
- L500: `set()` → `seen`
- L504: `not self.checked[path]` → `self.checked[path]` [conditional]
- L507: `'break'` → `return`

### `pypacker_v4_1.py::Application.set_all`
- Input: `self`
- Input: `flag`
- L511: `flag` → `self.checked[p]` [conditional]

### `pypacker_v4_1.py::Application.refresh_status`
- Input: `self`
- L515: `sum(self.checked.values())` → `n`
- L516: `sum((v.get() for v in self.section_vars.values()))` → `sections`

### `pypacker_v4_1.py::Application.selected_and_budget`
- Input: `self`
- L522: `None` → `return` [conditional]
- L524: `int(self.token_budget.get().strip())` → `budget` [conditional]
- L529: `None` → `return` [conditional]
- L530: `[p for p in self.files if self.checked[p]]` → `selected`
- L533: `None` → `return` [conditional]
- L534: `(selected, budget)` → `return`

### `pypacker_v4_1.py::Application.preview_split`
- Input: `self`
- L537: `self.selected_and_budget()` → `args`
- L539: `None` → `return` [conditional]
- L540: `args` → `(selected, budget)`
- L541: `plan_parts(self.root_folder, selected, self.files, budget, {k for k, v in self.section_vars.items() if v.get()})` → `plans`
- L542: `[f'提案: {len(plans)}分割（目標: {budget:,}トークン/分割）', '※ 推定値であり、Copilotの上限を示しません。', '']` → `lines`
- L545: `sorted({p.relative_to(self.root_folder).parts[0] for p in part['paths']})` → `folders` [conditional]
- L546: `'【予算超過】' if part['oversize'] else ''` → `warning` [conditional]

### `pypacker_v4_1.py::Application.export_split`
- Input: `self`
- L552: `self.selected_and_budget()` → `args`
- L554: `None` → `return` [conditional]
- L555: `args` → `(selected, budget)`
- L556: `{key for key, var in self.section_vars.items() if var.get()}` → `sections`
- L559: `None` → `return` [conditional]
- L560: `filedialog.askdirectory(parent=self, title='分割Markdownの保存フォルダ')` → `folder`
- L562: `None` → `return` [conditional]
- L564: `export_structured(self.root_folder, selected, self.files, sections, folder, budget)` → `(written, plans)` [conditional]
- L568: `None` → `return` [conditional]

### `pypacker_v4_1.py::Application.export`
- Input: `self`
- L575: `None` → `return` [conditional]
- L576: `[p for p in self.files if self.checked[p]]` → `selected`
- L577: `{key for key, var in self.section_vars.items() if var.get()}` → `sections`
- L580: `None` → `return` [conditional]
- L581: `filedialog.asksaveasfilename(parent=self, title='Markdownを保存', defaultextension='.md', initialfile=self.root_folder.name + '_source_bundle.md', filetypes=[('Markdown', '*.md')])` → `target`
- L585: `None` → `return` [conditional]
- L589: `make_markdown(self.root_folder, selected, self.files, sections)` → `text` [conditional]
- L593: `None` → `return` [conditional]

## Unresolved References

> 通常表示は動的操作・間接呼び出し・曖昧な候補のみ。未表示の呼び出しも内部には保持します。

- `packer_v4_1_analysis.py::Outline.block` L101: `getattr()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::analyze_project` L175: `collect()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis` L301: `grouped()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis` L314: `grouped()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis` L315: `grouped()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis` L333: `noteworthy()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis.grouped` L268: `Counter()` [unresolved] dynamic or indirect call; target not proven
- `packer_v4_1_analysis.py::render_analysis.grouped` L268: `key()` [unresolved] dynamic or indirect call; target not proven
- `pypacker_v4_1.py::make_markdown` L298: `rel()` [unresolved] dynamic or indirect call; target not proven
- `pypacker_v4_1.py::make_markdown` L304: `rel()` [unresolved] dynamic or indirect call; target not proven
- `pypacker_v4_1.py::make_markdown` L311: `rel()` [unresolved] dynamic or indirect call; target not proven
- `pypacker_v4_1.py::make_markdown` L316: `rel()` [unresolved] dynamic or indirect call; target not proven
- `pypacker_v4_1.py::make_markdown` L331: `rel()` [unresolved] dynamic or indirect call; target not proven

