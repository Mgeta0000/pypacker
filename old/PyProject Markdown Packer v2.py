#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PyProject Markdown Packer v2. Python 3.10+, standard library only."""
import ast
import os
import re
import tokenize
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

EXCLUDED = {'.git', '.venv', 'venv', '__pycache__', '.mypy_cache', '.pytest_cache',
            '.tox', 'node_modules', 'build', 'dist', '.idea', '.vscode'}
SECTIONS = [('overview', '概要'), ('files', 'ファイル一覧'),
            ('dependencies', 'ファイル間依存関係'),
            ('definitions', 'クラス・関数・import一覧'),
            ('source', 'ソースコード全文')]


def discover(folder):
    found = []
    for here, dirs, names in os.walk(folder, followlinks=False):
        dirs[:] = sorted(x for x in dirs if x not in EXCLUDED and not x.startswith('.')
                         and not (Path(here) / x).is_symlink())
        found.extend((Path(here) / n).resolve() for n in sorted(names)
                     if n.lower().endswith('.py') and not (Path(here) / n).is_symlink())
    return sorted(found)


def name_for(path, root):
    bits = list(path.relative_to(root).with_suffix('').parts)
    if bits[-1] == '__init__':
        bits.pop()
    names = ['.'.join(bits)] if bits else []
    if len(bits) > 1 and bits[0] == 'src':
        names.append('.'.join(bits[1:]))
    return [n for n in names if n]


def unparse(node):
    try:
        return ast.unparse(node)
    except (ValueError, RecursionError, TypeError):
        return '?'


def function_signature(node):
    args = node.args
    pos = args.posonlyargs + args.args
    defaults = [None] * (len(pos) - len(args.defaults)) + args.defaults
    items = []
    for i, (arg, default) in enumerate(zip(pos, defaults)):
        text = arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')
        if default is not None:
            text += '=' + unparse(default)
        items.append(text)
        if args.posonlyargs and i + 1 == len(args.posonlyargs):
            items.append('/')
    if args.vararg:
        items.append('*' + args.vararg.arg + (': ' + unparse(args.vararg.annotation) if args.vararg.annotation else ''))
    elif args.kwonlyargs:
        items.append('*')
    for arg, default in zip(args.kwonlyargs, args.kw_defaults):
        text = arg.arg + (': ' + unparse(arg.annotation) if arg.annotation else '')
        if default is not None:
            text += '=' + unparse(default)
        items.append(text)
    if args.kwarg:
        items.append('**' + args.kwarg.arg + (': ' + unparse(args.kwarg.annotation) if args.kwarg.annotation else ''))
    heading = ('async ' if isinstance(node, ast.AsyncFunctionDef) else '') + 'def ' + node.name
    return heading + '(' + ', '.join(items) + ')' + (' -> ' + unparse(node.returns) if node.returns else '')


class DefinitionVisitor(ast.NodeVisitor):
    def __init__(self):
        self.scope = []
        self.items = []

    def visit_ClassDef(self, node):
        full = '.'.join(self.scope + [node.name])
        self.items.append((node.lineno, 'class ' + full + '(' + ', '.join(unparse(x) for x in node.bases) + ')'))
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()

    def visit_FunctionDef(self, node):
        self.function(node)

    def visit_AsyncFunctionDef(self, node):
        self.function(node)

    def function(self, node):
        full = '.'.join(self.scope + [node.name])
        self.items.append((node.lineno, function_signature(node) + ('  [' + full + ']' if self.scope else '')))
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()


def analyze(path):
    info = {'path': path, 'source': '', 'classes': [], 'imports': [], 'error': None}
    try:
        with tokenize.open(path) as fp:
            info['source'] = fp.read()
        tree = ast.parse(info['source'], filename=str(path))
        collector = DefinitionVisitor()
        collector.visit(tree)
        info['classes'] = sorted(collector.items)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    statement = 'import ' + a.name + (' as ' + a.asname if a.asname else '')
                    info['imports'].append((node.lineno, statement, a.name, (), 0))
            elif isinstance(node, ast.ImportFrom):
                base = '.' * node.level + (node.module or '')
                statement = 'from ' + base + ' import ' + ', '.join(
                    a.name + (' as ' + a.asname if a.asname else '') for a in node.names)
                info['imports'].append((node.lineno, statement, node.module or '',
                                        tuple(a.name for a in node.names), node.level))
        info['imports'].sort()
    except (OSError, UnicodeError, SyntaxError, ValueError) as exc:
        info['error'] = type(exc).__name__ + ': ' + str(exc)
    return info


def dependencies(info, root, aliases):
    parts = list(info['path'].relative_to(root).with_suffix('').parts)
    if parts[-1] != '__init__':
        parts.pop()
    else:
        parts.pop()
    prefixes = [parts]
    if len(parts) > 1 and parts[0] == 'src':
        prefixes.append(parts[1:])
    targets = defaultdict(list)
    for line, stmt, mod, names, level in info['imports']:
        candidates = []
        if level:
            for pkg in prefixes:
                if level <= len(pkg) + 1:
                    bits = pkg[:len(pkg) - level + 1] + ([mod] if mod else [])
                    base = '.'.join(bits)
                    candidates.append(base)
                    candidates.extend(base + '.' + n if base else n for n in names if n != '*')
        else:
            candidates.append(mod)
            candidates.extend(mod + '.' + n for n in names if n != '*')
        resolved = set()
        for candidate in candidates:
            while candidate:
                resolved.update(aliases.get(candidate, set()))
                candidate = candidate.rpartition('.')[0]
        resolved.discard(info['path'])
        for target in resolved:
            targets[target].append((line, stmt))
    return targets


def make_markdown(root, selected, known, sections=None):
    """Build one Markdown. sections is a set of keys in SECTIONS."""
    chosen = set(sections if sections is not None else (k for k, _ in SECTIONS))
    root = Path(root).resolve()
    selected = sorted({Path(x).resolve() for x in selected})
    known = sorted({Path(x).resolve() for x in known})
    if not selected or not chosen:
        raise ValueError('ファイルと収録内容をそれぞれ1つ以上選択してください。')
    if any(not p.is_file() or not p.is_relative_to(root) for p in selected):
        raise ValueError('選択ファイルが存在しないかルート外です。')
    details = [analyze(path) for path in selected]
    rel = lambda p: p.relative_to(root).as_posix()
    out = ['# Python Project Source Bundle', '',
           '> Python ASTを用いた静的解析です。コードの実行はしていません。',
           '> 依存関係はimportからの推定です。動的importや関数呼出しは解析対象外です。', '']
    if 'overview' in chosen:
        out += ['## 概要', '',
                '- 生成日時: ' + datetime.now().astimezone().isoformat(timespec='seconds'),
                '- ルートフォルダ: `' + root.name + '`',
                '- 収録Pythonファイル数: ' + str(len(selected)),
                '- 収録ソース文字数: ' + format(sum(len(d['source']) for d in details), ','), '']
    if 'files' in chosen:
        out += ['## ファイル一覧', '']
        out += ['- `' + rel(d['path']) + '`' for d in details]
        out.append('')
    if 'dependencies' in chosen:
        aliases = defaultdict(set)
        for p in known:
            for mod in name_for(p, root):
                aliases[mod].add(p)
        out += ['## ファイル間の依存関係（importに基づく推定）', '']
        for d in details:
            out.append('### `' + rel(d['path']) + '`')
            deps = dependencies(d, root, aliases)
            if not deps:
                out.append('- プロジェクト内の依存先は検出されませんでした。')
            for dest in sorted(deps):
                hint = '（本文未収録）' if dest not in selected else ''
                why = '; '.join('L' + str(line) + ': `' + stmt + '`' for line, stmt in deps[dest])
                out.append('- → `' + rel(dest) + '` ' + hint + ' ' + why)
            out.append('')
    if 'definitions' in chosen:
        out += ['## クラス・関数・import一覧', '']
        for d in details:
            out.append('### `' + rel(d['path']) + '`')
            if d['error']:
                out.append('- **解析の注意:** ' + d['error'])
            out.append('**定義**')
            out += ['- L' + str(line) + ': `' + text + '`' for line, text in d['classes']] or ['- なし']
            out.append('**import**')
            out += ['- L' + str(line) + ': `' + stmt + '`' for line, stmt, _, _, _ in d['imports']] or ['- なし']
            out.append('')
    if 'source' in chosen:
        out += ['## ソースコード全文', '']
        for d in details:
            name = rel(d['path'])
            fence = '`' * max(3, max((len(x) for x in re.findall(r'`+', d['source'])), default=0) + 1)
            out += ['### `' + name + '`', '', '**FILE START: `' + name + '`**', '',
                    fence + 'python', d['source'].rstrip('\n'), fence, '',
                    '**FILE END: `' + name + '`**', '']
    return '\n'.join(out) + '\n'


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('PyProject Markdown Packer v2')
        self.geometry('1020x760')
        self.minsize(720, 530)
        self.root_folder = None
        self.files = []
        self.checked = {}
        self.node_path = {}
        self.folder_nodes = set()
        self.file_nodes = {}
        self.section_vars = {key: tk.BooleanVar(value=True) for key, _ in SECTIONS}
        self.build()

    def build(self):
        layout = ttk.Frame(self, padding=12)
        layout.pack(fill='both', expand=True)
        ttk.Label(layout, text='Pythonプロジェクト → Markdown', font=('', 16, 'bold')).pack(anchor='w')
        row = ttk.Frame(layout)
        row.pack(fill='x', pady=(10, 4))
        ttk.Button(row, text='フォルダを選択', command=self.choose_folder).pack(side='left', padx=(0, 8))
        ttk.Button(row, text='Pythonファイルを選択（複数可）', command=self.choose_files).pack(side='left')
        self.location = tk.StringVar(value='対象が未選択です。')
        ttk.Label(layout, textvariable=self.location, wraplength=960).pack(anchor='w', pady=3)
        options = ttk.LabelFrame(layout, text='Markdownに収録する内容')
        options.pack(fill='x', pady=(10, 8))
        for i, (key, label) in enumerate(SECTIONS):
            ttk.Checkbutton(options, text=label, variable=self.section_vars[key],
                            command=self.refresh_status).grid(row=i // 3, column=i % 3,
                                                               sticky='w', padx=14, pady=5)
        controls = ttk.Frame(layout)
        controls.pack(fill='x', pady=(5, 4))
        ttk.Label(controls, text='収録するPythonファイル（フォルダ単位でも切替可能）').pack(side='left')
        ttk.Button(controls, text='全選択', command=lambda: self.set_all(True)).pack(side='right')
        ttk.Button(controls, text='全解除', command=lambda: self.set_all(False)).pack(side='right', padx=5)
        pane = ttk.Frame(layout)
        pane.pack(fill='both', expand=True)
        self.tree = ttk.Treeview(pane, columns=('size',), show='tree headings', selectmode='extended')
        self.tree.heading('#0', text='プロジェクト / フォルダ / ファイル')
        self.tree.heading('size', text='サイズ (KB)')
        self.tree.column('#0', minwidth=330, width=730, stretch=True)
        self.tree.column('size', minwidth=90, width=100, anchor='e', stretch=False)
        scroll = ttk.Scrollbar(pane, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side='left', fill='both', expand=True)
        scroll.pack(side='right', fill='y')
        self.tree.bind('<ButtonRelease-1>', self.on_click)
        self.tree.bind('<space>', self.on_space)
        bottom = ttk.Frame(layout)
        bottom.pack(fill='x', pady=(10, 0))
        self.status = tk.StringVar(value='対象を指定してください。')
        ttk.Label(bottom, textvariable=self.status).pack(side='left')
        ttk.Button(bottom, text='Markdownを書き出す…', command=self.export).pack(side='right')
        ttk.Label(layout, text='注意: ソース内の秘密情報を共有前に確認してください。',
                  foreground='#915000').pack(anchor='w', pady=(9, 0))

    def choose_folder(self):
        folder = filedialog.askdirectory(parent=self, title='Pythonプロジェクトを選択')
        if folder:
            root = Path(folder).resolve()
            self.load(root, discover(root))

    def choose_files(self):
        names = filedialog.askopenfilenames(parent=self, title='Pythonファイルを選択',
                                            filetypes=[('Pythonファイル', '*.py')])
        if not names:
            return
        files = [Path(n).resolve() for n in names]
        try:
            root = Path(os.path.commonpath([str(p.parent) for p in files]))
        except ValueError:
            messagebox.showerror('エラー', '異なるドライブ間のファイルはまとめられません。')
            return
        self.load(root, files)

    def load(self, root, files):
        self.root_folder = root
        self.files = sorted(set(files))
        self.checked = {p: True for p in self.files}
        self.node_path.clear()
        self.folder_nodes.clear()
        self.file_nodes.clear()
        self.tree.delete(*self.tree.get_children())
        # Use synthetic iids so the path can be an arbitrary Windows pathname.
        root_id = 'folder:root'
        self.node_path[root_id] = root
        self.folder_nodes.add(root_id)
        self.tree.insert('', 'end', iid=root_id, text='☑  ' + root.name + '/', open=True)
        dir_ids = {(): root_id}
        for index, path in enumerate(self.files):
            parts = path.relative_to(root).parts
            parent = root_id
            for j in range(len(parts) - 1):
                key = parts[:j + 1]
                iid = dir_ids.get(key)
                if iid is None:
                    iid = 'folder:' + str(len(dir_ids))
                    dir_ids[key] = iid
                    self.folder_nodes.add(iid)
                    self.node_path[iid] = root.joinpath(*key)
                    self.tree.insert(parent, 'end', iid=iid, text='☑  ' + parts[j] + '/', open=True)
                parent = iid
            iid = 'file:' + str(index)
            self.file_nodes[path] = iid
            self.node_path[iid] = path
            try:
                size = f'{path.stat().st_size / 1024:,.1f}'
            except OSError:
                size = '?'
            self.tree.insert(parent, 'end', iid=iid, text='☑  ' + path.name, values=(size,))
        self.location.set('ルート: ' + str(root))
        self.refresh_status()

    def descendant_files(self, iid):
        if iid not in self.folder_nodes:
            return [self.node_path[iid]]
        result = []
        for child in self.tree.get_children(iid):
            result.extend(self.descendant_files(child))
        return result

    def redraw(self):
        for iid, path in self.node_path.items():
            if iid in self.folder_nodes:
                descendants = self.descendant_files(iid)
                count = sum(self.checked.get(p, False) for p in descendants)
                marker = '☑' if count == len(descendants) and descendants else ('☐' if count == 0 else '◩')
                name = (self.root_folder.name if iid == 'folder:root' else path.name) + '/'
            else:
                marker = '☑' if self.checked[path] else '☐'
                name = path.name
            self.tree.item(iid, text=f'{marker}  {name}')
        self.refresh_status()

    def toggle(self, iid):
        paths = self.descendant_files(iid)
        target = not all(self.checked[p] for p in paths)
        for p in paths:
            self.checked[p] = target
        self.redraw()

    def on_click(self, event):
        iid = self.tree.identify_row(event.y)
        if not iid or iid not in self.node_path:
            return
        if self.tree.identify_region(event.x, event.y) != 'tree':
            return
        if 'indicator' in self.tree.identify_element(event.x, event.y).lower():
            return  # Let the native disclosure triangle expand/collapse.
        self.toggle(iid)

    def on_space(self, _event):
        ids = self.tree.selection()
        seen = set()
        for iid in ids:
            for path in self.descendant_files(iid):
                if path not in seen:
                    self.checked[path] = not self.checked[path]
                    seen.add(path)
        self.redraw()
        return 'break'

    def set_all(self, flag):
        for p in self.checked:
            self.checked[p] = flag
        self.redraw()

    def refresh_status(self):
        n = sum(self.checked.values())
        sections = sum(v.get() for v in self.section_vars.values())
        self.status.set(f'選択 {n}/{len(self.files)} ファイル、収録内容 {sections}/{len(SECTIONS)} 項目')

    def export(self):
        if not self.root_folder:
            messagebox.showwarning('未選択', '最初にフォルダまたはファイルを選択してください。')
            return
        selected = [p for p in self.files if self.checked[p]]
        sections = {key for key, var in self.section_vars.items() if var.get()}
        if not selected or not sections:
            messagebox.showwarning('未選択', '収録するファイルと内容をそれぞれ選択してください。')
            return
        target = filedialog.asksaveasfilename(parent=self, title='Markdownを保存',
                defaultextension='.md', initialfile=self.root_folder.name + '_source_bundle.md',
                filetypes=[('Markdown', '*.md')])
        if not target:
            return
        try:
            if Path(target).suffix.lower() != '.md':
                raise ValueError('出力先は .md ファイルにしてください。')
            text = make_markdown(self.root_folder, selected, self.files, sections)
            Path(target).write_text(text, encoding='utf-8')
        except Exception as exc:
            messagebox.showerror('書き出し失敗', str(exc))
            return
        messagebox.showinfo('完了', f'Markdownを出力しました。\n{target}\n'
                               f'{len(selected)}ファイル / {len(text):,}文字')


if __name__ == '__main__':
    Application().mainloop()
