#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PyProject Markdown Packer: Tkinter GUI and AST-based source inventory.
Python 3.10+ / standard library only. No analyzed source is executed.
"""

import ast
import io
import os
import sys
import tokenize
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

SKIP_DIRS = {".git", ".hg", ".svn", ".venv", "venv", "env", "__pycache__",
             ".mypy_cache", ".pytest_cache", ".tox", "node_modules", "build",
             "dist", ".idea", ".vscode", ".ruff_cache"}
MAX_FILE_WARNING = 1_000_000


def find_python_files(folder):
    """Scan recursively without following directory symlinks."""
    root = Path(folder).resolve()
    found = []
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS
                         and not d.startswith('.') and not (Path(current) / d).is_symlink())
        for name in sorted(files):
            p = Path(current) / name
            if p.suffix.lower() == '.py' and not p.is_symlink():
                found.append(p.resolve())
    return sorted(found, key=lambda p: str(p).lower())


def read_code(path):
    with tokenize.open(path) as f:
        return f.read()


def module_names(path, root):
    """Possible absolute import names. Handle conventional `src/` layout too."""
    try:
        rel = path.relative_to(root)
    except ValueError:
        return []
    parts = list(rel.with_suffix('').parts)
    if parts[-1] == '__init__':
        parts.pop()
    variants = ['.'.join(parts)] if parts else []
    if len(parts) > 1 and parts[0] == 'src':
        variants.append('.'.join(parts[1:]))
    return [x for x in variants if x]


def expr_text(node):
    if node is None:
        return ''
    try:
        return ast.unparse(node)
    except (ValueError, TypeError, RecursionError):
        return '?'


def signature(node):
    args = node.args
    pos = list(args.posonlyargs) + list(args.args)
    ndefaults = len(args.defaults)
    pieces = []
    for i, arg in enumerate(pos):
        part = arg.arg + (': ' + expr_text(arg.annotation) if arg.annotation else '')
        k = i - (len(pos) - ndefaults)
        if k >= 0:
            part += '=' + expr_text(args.defaults[k])
        pieces.append(part)
        if args.posonlyargs and i == len(args.posonlyargs) - 1:
            pieces.append('/')
    if args.vararg:
        var = '*' + args.vararg.arg
        if args.vararg.annotation:
            var += ': ' + expr_text(args.vararg.annotation)
        pieces.append(var)
    elif args.kwonlyargs:
        pieces.append('*')
    for arg, default in zip(args.kwonlyargs, args.kw_defaults):
        part = arg.arg + (': ' + expr_text(arg.annotation) if arg.annotation else '')
        if default is not None:
            part += '=' + expr_text(default)
        pieces.append(part)
    if args.kwarg:
        kwa = '**' + args.kwarg.arg
        if args.kwarg.annotation:
            kwa += ': ' + expr_text(args.kwarg.annotation)
        pieces.append(kwa)
    result = ('async ' if isinstance(node, ast.AsyncFunctionDef) else '')
    result += 'def ' + node.name + '(' + ', '.join(pieces) + ')'
    if node.returns:
        result += ' -> ' + expr_text(node.returns)
    return result


class DefinitionCollector(ast.NodeVisitor):
    """Capture nested definitions while retaining their qualified scope."""
    def __init__(self):
        self.scope = []
        self.definitions = []

    def visit_ClassDef(self, node):
        name = '.'.join(self.scope + [node.name])
        bases = ', '.join(expr_text(x) for x in node.bases)
        self.definitions.append((node.lineno, 'class', name, bases))
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()

    def visit_FunctionDef(self, node):
        self._function(node)

    def visit_AsyncFunctionDef(self, node):
        self._function(node)

    def _function(self, node):
        name = '.'.join(self.scope + [node.name])
        self.definitions.append((node.lineno, 'function', name, signature(node)))
        self.scope.append(node.name)
        self.generic_visit(node)
        self.scope.pop()


def import_records(tree):
    """(display string, imported module, from-import names, level)."""
    records = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                disp = 'import ' + alias.name + (' as ' + alias.asname if alias.asname else '')
                records.append((node.lineno, disp, alias.name, (), 0))
        elif isinstance(node, ast.ImportFrom):
            base = '.' * node.level + (node.module or '')
            names = tuple(x.name for x in node.names)
            disp = 'from ' + base + ' import ' + ', '.join(
                x.name + (' as ' + x.asname if x.asname else '') for x in node.names)
            records.append((node.lineno, disp, node.module or '', names, node.level))
    return sorted(records)


def inspect_file(path):
    item = {'path': path, 'source': '', 'definitions': [], 'imports': [], 'error': None}
    try:
        item['source'] = read_code(path)
        tree = ast.parse(item['source'], filename=str(path))
        visitor = DefinitionCollector()
        visitor.visit(tree)
        item['definitions'] = sorted(visitor.definitions)
        item['imports'] = import_records(tree)
    except (OSError, UnicodeError, SyntaxError, ValueError) as exc:
        item['error'] = f'{type(exc).__name__}: {exc}'
    return item


def resolve_dependencies(item, aliases, root):
    """Static guess at project-local imports; cannot analyze dynamic imports."""
    path = item['path']
    rel = path.relative_to(root)
    parts = list(rel.with_suffix('').parts)
    if parts[-1] == '__init__':
        parts.pop()
    else:
        parts = parts[:-1]
    package = '.'.join(parts)
    # src layout gives a second possible package namespace.
    packages = [package]
    if package.startswith('src.'):
        packages.append(package[4:])
    deps = {}
    for line, display, module, names, level in item['imports']:
        candidates = []
        if level:
            for pkg in packages:
                prefix = pkg.split('.') if pkg else []
                if level <= len(prefix) + 1:
                    anchor = prefix[:len(prefix) - (level - 1)]
                    base = '.'.join(anchor + ([module] if module else []))
                    candidates.append(base)
                    candidates.extend(base + '.' + n if base else n for n in names if n != '*')
        else:
            candidates.append(module)
            candidates.extend(module + '.' + n for n in names if n != '*')
        matches = set()
        for candidate in candidates:
            while candidate:
                matches.update(aliases.get(candidate, set()))
                candidate = candidate.rpartition('.')[0]
        matches.discard(path)
        for dest in matches:
            deps.setdefault(dest, []).append((line, display))
    return deps


def safe_markdown_fence(source):
    longest = max((len(x) for x in __import__('re').findall(r'`+', source)), default=0)
    return '`' * max(3, longest + 1)


def generate_markdown(root, selected, known_files=None):
    root = Path(root).resolve()
    selected = sorted({Path(x).resolve() for x in selected}, key=lambda p: str(p).lower())
    known_files = sorted({Path(x).resolve() for x in (known_files or selected)})
    known_files = [p for p in known_files if p.is_relative_to(root)]
    if not selected:
        raise ValueError('Pythonファイルを1つ以上選択してください。')
    if not all(p.is_file() and p.is_relative_to(root) for p in selected):
        raise ValueError('指定したルート外、または存在しないファイルを含みます。')
    aliases = defaultdict(set)
    for p in known_files:
        for module in module_names(p, root):
            aliases[module].add(p)
    inspected = [inspect_file(p) for p in selected]
    selected_set = set(selected)
    path_label = lambda p: p.relative_to(root).as_posix()
    dependencies = {i['path']: resolve_dependencies(i, aliases, root) for i in inspected}
    out = []
    add = out.append
    add('# Python Project Source Bundle\n')
    add('> 自動生成したソースコード資料。ソースは実行せず、Python ASTにより静的解析しています。')
    add('> 依存関係はimport文からの推定で、動的import・実行時依存・呼び出し関係を保証しません。\n')
    add('## 1. 概要\n')
    add(f'- 生成日時（ローカル）: {datetime.now().astimezone().isoformat(timespec="seconds")}')
    add(f'- ルートフォルダ名: `{root.name}`')
    add(f'- 収録: {len(inspected)} Pythonファイル')
    add(f'- ソース総文字数: {sum(len(i["source"]) for i in inspected):,}')
    add('- 記載パスはルートからの相対パス。')
    add('\n## 2. ファイル一覧\n')
    for item in inspected:
        add(f'- `{path_label(item["path"])}`')
    add('\n## 3. ファイル間依存関係（importに基づく推定）\n')
    for item in inspected:
        p = item['path']
        add(f'### `{path_label(p)}`')
        deps = dependencies[p]
        if not deps:
            add('- 対象プロジェクト内の依存先は検出されませんでした。')
        else:
            for dep in sorted(deps, key=path_label):
                flag = '' if dep in selected_set else ' **[本文未収録]**'
                add(f'- → `{path_label(dep)}`{flag} （' + '; '.join(
                    f'L{lineno}: `{stmt}`' for lineno, stmt in deps[dep]) + '）')
    add('\n## 4. クラス・関数・インポート一覧\n')
    for item in inspected:
        add(f'### `{path_label(item["path"])}`')
        if item['error']:
            add(f'- **解析の注意**: {item["error"]}')
        add('**定義**')
        if not item['definitions']:
            add('- （検出なし）')
        for line, kind, name, extra in item['definitions']:
            text = 'class ' + name + '(' + extra + ')' if kind == 'class' else extra
            add(f'- L{line}: `{text}`' + (f'  [修飾名: `{name}`]' if kind == 'function' and '.' in name else ''))
        add('\n**import**')
        if not item['imports']:
            add('- （検出なし）')
        for line, display, _mod, _names, _level in item['imports']:
            add(f'- L{line}: `{display}`')
        add('')
    add('## 5. 全ソースコード\n')
    for item in inspected:
        label = path_label(item['path'])
        add(f'### `{label}`\n')
        add(f'**FILE START: `{label}`**\n')
        fence = safe_markdown_fence(item['source'])
        add(fence + 'python')
        add(item['source'].rstrip('\n'))
        add(fence)
        add(f'\n**FILE END: `{label}`**\n')
    return '\n'.join(out) + '\n'


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('PyProject Markdown Packer')
        self.geometry('1010x700')
        self.minsize(700, 450)
        self.root_folder = None
        self.files = []
        self.checked = {}
        self._build()

    def _build(self):
        shell = ttk.Frame(self, padding=12)
        shell.pack(fill='both', expand=True)
        ttk.Label(shell, text='Pythonプロジェクト → Markdown', font=('', 16, 'bold')).pack(anchor='w')
        toolbar = ttk.Frame(shell)
        toolbar.pack(fill='x', pady=(10, 6))
        ttk.Button(toolbar, text='フォルダを選択', command=self.choose_folder).pack(side='left', padx=(0, 5))
        ttk.Button(toolbar, text='Pythonファイルを選択（複数可）', command=self.choose_files).pack(side='left')
        self.location = tk.StringVar(value='対象が未選択です')
        ttk.Label(shell, textvariable=self.location, wraplength=900).pack(anchor='w', pady=3)
        line = ttk.Frame(shell)
        line.pack(fill='x', pady=(12, 4))
        ttk.Label(line, text='収録するファイル（チェックを変更できます）').pack(side='left')
        ttk.Button(line, text='全選択', command=lambda: self.set_all(True)).pack(side='right', padx=(4, 0))
        ttk.Button(line, text='全解除', command=lambda: self.set_all(False)).pack(side='right')
        frame = ttk.Frame(shell)
        frame.pack(fill='both', expand=True)
        self.tree = ttk.Treeview(frame, columns=('size',), show='tree headings', selectmode='extended')
        self.tree.heading('#0', text='☑ / ☐ ファイル（クリックで切替）', anchor='w')
        self.tree.heading('size', text='サイズ (KB)')
        self.tree.column('#0', width=680, stretch=True)
        self.tree.column('size', width=110, anchor='e', stretch=False)
        scroll = ttk.Scrollbar(frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side='left', fill='both', expand=True)
        scroll.pack(side='right', fill='y')
        self.tree.bind('<ButtonRelease-1>', self.toggle_at)
        self.tree.bind('<space>', self.toggle_marked)
        bottom = ttk.Frame(shell)
        bottom.pack(fill='x', pady=(10, 0))
        self.status = tk.StringVar(value='ファイルを選んでください。')
        ttk.Label(bottom, textvariable=self.status).pack(side='left')
        ttk.Button(bottom, text='Markdownを書き出す…', command=self.export).pack(side='right')
        ttk.Label(shell, text='注意: APIキー・パスワード・個人情報を含むコードは共有前に確認してください。',
                  foreground='#9a4f00').pack(anchor='w', pady=(9, 0))

    def choose_folder(self):
        folder = filedialog.askdirectory(parent=self, title='Pythonプロジェクトのルートフォルダを選択')
        if not folder:
            return
        root = Path(folder).resolve()
        self.load_files(root, find_python_files(root))

    def choose_files(self):
        paths = filedialog.askopenfilenames(parent=self, title='Pythonファイルを選択',
                                            filetypes=[('Pythonソース', '*.py')])
        if not paths:
            return
        selected = [Path(p).resolve() for p in paths]
        try:
            root = Path(os.path.commonpath([str(p.parent) for p in selected]))
        except ValueError:
            messagebox.showerror('エラー', '異なるドライブにまたがるファイルは選択できません。')
            return
        self.load_files(root, selected)

    def load_files(self, root, files):
        self.root_folder = root
        self.files = sorted(set(files), key=lambda p: str(p).lower())
        self.checked = {p: True for p in self.files}
        self.tree.delete(*self.tree.get_children())
        for n, p in enumerate(self.files):
            relative = p.relative_to(root).as_posix()
            try:
                size = f'{p.stat().st_size / 1024:,.1f}'
            except OSError:
                size = '?'
            self.tree.insert('', 'end', iid=str(n), text='☑  ' + relative, values=(size,))
        self.location.set('ルート: ' + str(root))
        self.update_status()

    def update_status(self):
        n = sum(self.checked.values())
        self.status.set(f'選択 {n} / {len(self.files)} ファイル')

    def refresh(self, ids):
        for iid in ids:
            p = self.files[int(iid)]
            text = ('☑  ' if self.checked[p] else '☐  ') + p.relative_to(self.root_folder).as_posix()
            self.tree.item(iid, text=text)
        self.update_status()

    def toggle_at(self, event):
        if self.tree.identify_region(event.x, event.y) != 'tree':
            return
        iid = self.tree.identify_row(event.y)
        if iid:
            p = self.files[int(iid)]
            self.checked[p] = not self.checked[p]
            self.refresh([iid])

    def toggle_marked(self, _event=None):
        ids = self.tree.selection()
        if not ids:
            return 'break'
        for iid in ids:
            p = self.files[int(iid)]
            self.checked[p] = not self.checked[p]
        self.refresh(ids)
        return 'break'

    def set_all(self, value):
        for p in self.checked:
            self.checked[p] = value
        self.refresh(self.tree.get_children())

    def export(self):
        if not self.root_folder:
            messagebox.showwarning('未選択', 'フォルダまたはファイルを指定してください。')
            return
        selected = [p for p in self.files if self.checked[p]]
        if not selected:
            messagebox.showwarning('未選択', '出力するPythonファイルをチェックしてください。')
            return
        big = [p for p in selected if p.stat().st_size > MAX_FILE_WARNING]
        if big and not messagebox.askyesno('大きなファイル',
                f'{len(big)}個のファイルが1 MBを超えています。出力を続けますか？'):
            return
        target = filedialog.asksaveasfilename(parent=self, title='Markdownの保存先',
            defaultextension='.md', initialfile=self.root_folder.name + '_source_bundle.md',
            filetypes=[('Markdown', '*.md')])
        if not target:
            return
        try:
            data = generate_markdown(self.root_folder, selected, self.files)
            # Avoid accidental overwriting of source files (only .md allowed).
            if Path(target).suffix.lower() != '.md':
                raise ValueError('出力ファイルの拡張子は .md にしてください。')
            Path(target).write_text(data, encoding='utf-8')
        except Exception as exc:
            messagebox.showerror('出力失敗', str(exc))
            return
        messagebox.showinfo('完了', f'Markdownを出力しました。\n{target}\n{len(selected)}ファイル / {len(data):,}文字')


if __name__ == '__main__':
    App().mainloop()
