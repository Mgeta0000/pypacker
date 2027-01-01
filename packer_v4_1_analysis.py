"""Conservative AST-based project understanding for Markdown Packer v4."""
import ast
import builtins
import tokenize
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path


def text(node):
    try:
        return ast.unparse(node)
    except (ValueError, TypeError, RecursionError):
        return '?'


@dataclass
class FunctionInfo:
    id: str
    file: str
    name: str
    line: int
    params: list
    node: object = field(repr=False)
    outline: list = field(default_factory=list)
    flows: list = field(default_factory=list)
    returns: list = field(default_factory=list)
    calls: list = field(default_factory=list)


@dataclass
class CallInfo:
    caller: str
    expression: str
    file: str
    line: int
    column: int
    order: int
    callee: str = ''
    resolution: str = 'unresolved'
    reason: str = ''


@dataclass
class ProjectAnalysis:
    functions: dict = field(default_factory=dict)
    calls: list = field(default_factory=list)
    errors: dict = field(default_factory=dict)


class Outline:
    def __init__(self):
        self.lines = []
        self.flows = []
        self.returns = []

    def add(self, node, depth, label):
        self.lines.append('  ' * depth + f'L{node.lineno}: {label}')

    def block(self, statements, depth=0, conditional=False):
        for node in statements:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                self.add(node, depth, 'DEFINE ' + node.name + ' (body not executed here)')
                continue
            if isinstance(node, ast.If):
                self.add(node, depth, 'IF ' + text(node.test))
                self.block(node.body, depth + 1, True)
                if node.orelse:
                    self.add(node, depth, 'ELSE')
                    self.block(node.orelse, depth + 1, True)
            elif isinstance(node, (ast.For, ast.AsyncFor, ast.While)):
                header = ('WHILE ' + text(node.test) if isinstance(node, ast.While) else 'FOR ' + text(node.target) + ' IN ' + text(node.iter))
                self.add(node, depth, header)
                self.block(node.body, depth + 1, True)
                if node.orelse:
                    self.add(node, depth, 'LOOP ELSE')
                    self.block(node.orelse, depth + 1, True)
            elif isinstance(node, (ast.With, ast.AsyncWith)):
                self.add(node, depth, 'WITH ' + ', '.join(text(x.context_expr) for x in node.items))
                self.block(node.body, depth + 1, conditional)
            elif isinstance(node, ast.Match):
                self.add(node, depth, 'MATCH ' + text(node.subject))
                for case in node.cases:
                    self.lines.append('  ' * (depth + 1) + 'CASE ' + text(case.pattern) + ((' IF ' + text(case.guard)) if case.guard else ''))
                    self.block(case.body, depth + 2, True)
            elif isinstance(node, ast.Try):
                self.add(node, depth, 'TRY (exception propagation not analyzed)')
                self.block(node.body, depth + 1, True)
                for handler in node.handlers:
                    self.add(handler, depth, 'EXCEPT ' + (text(handler.type) if handler.type else ''))
                    self.block(handler.body, depth + 1, True)
                if node.orelse:
                    self.block(node.orelse, depth + 1, True)
                if node.finalbody:
                    self.add(node, depth, 'FINALLY')
                    self.block(node.finalbody, depth + 1, True)
            else:
                self.add(node, depth, text(node))
                if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                    target = ', '.join(text(t) for t in node.targets) if isinstance(node, ast.Assign) else text(node.target)
                    value = getattr(node, 'value', None)
                    if value is not None:
                        self.flows.append((node.lineno, text(value), target, conditional))
                elif isinstance(node, ast.Return):
                    value = text(node.value) if node.value else 'None'
                    self.returns.append(value)
                    self.flows.append((node.lineno, value, 'return', conditional))


class Calls(ast.NodeVisitor):
    def __init__(self):
        self.calls = []
    def visit_Call(self, node):
        self.calls.append(node)
        self.generic_visit(node)
    def visit_FunctionDef(self, node):
        return
    visit_AsyncFunctionDef = visit_FunctionDef
    def visit_ClassDef(self, node):
        return
    def visit_Lambda(self, node):
        return


def analyze_project(root, selected):
    root = Path(root).resolve()
    result = ProjectAnalysis()
    modules = {}
    trees = {}
    imports = {}
    for path in sorted(set(Path(p).resolve() for p in selected)):
        rel = path.relative_to(root).as_posix()
        mod = '.'.join(Path(rel).with_suffix('').parts)
        if mod.endswith('.__init__'):
            mod = mod[:-9]
        modules[mod] = rel
        if mod.startswith('src.'):
            modules.setdefault(mod[4:], rel)
        try:
            with tokenize.open(path) as fp:
                tree = ast.parse(fp.read(), filename=rel)
            trees[rel] = tree
        except (OSError, UnicodeError, SyntaxError, ValueError) as exc:
            result.errors[rel] = f'{type(exc).__name__}: {exc}'
            continue
        bindings = {}
        for node in tree.body:
            if isinstance(node, ast.Import):
                for a in node.names:
                    bindings[a.asname or a.name.split('.')[0]] = a.name if a.asname else a.name.split('.')[0]
            elif isinstance(node, ast.ImportFrom):
                package = mod if path.name == '__init__.py' else mod.rpartition('.')[0]
                bits = package.split('.') if package else []
                base = '.'.join(bits[:len(bits) - node.level + 1] + ([node.module] if node.module else [])) if node.level else (node.module or '')
                for a in node.names:
                    bindings[a.asname or a.name] = base + '.' + a.name if base else a.name
        imports[rel] = bindings
        def collect(nodes, scope=''):
            for node in nodes:
                if isinstance(node, ast.ClassDef):
                    collect(node.body, scope + node.name + '.')
                elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    name = scope + node.name
                    ident = rel + '::' + name
                    args = node.args
                    params = [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]
                    if args.vararg: params.append('*' + args.vararg.arg)
                    if args.kwarg: params.append('**' + args.kwarg.arg)
                    fn = FunctionInfo(ident, rel, name, node.lineno, params, node)
                    outline = Outline()
                    outline.block(node.body)
                    fn.outline, fn.flows, fn.returns = outline.lines, outline.flows, outline.returns
                    result.functions[ident] = fn
                    collect(node.body, name + '.')
        collect(tree.body)
    by_name = defaultdict(set)
    for fid, fn in result.functions.items():
        mod = next((m for m, r in modules.items() if r == fn.file), '')
        by_name[(fn.file, fn.name)].add(fid)
        if mod: by_name[(mod, fn.name)].add(fid)
    for fid, fn in result.functions.items():
        visitor = Calls()
        for statement in fn.node.body:
            visitor.visit(statement)
        for order, node in enumerate(sorted(visitor.calls, key=lambda n: (n.lineno, n.col_offset)), 1):
            expr = text(node.func)
            call = CallInfo(fid, expr, fn.file, node.lineno, node.col_offset, order)
            candidates = set()
            bindings = imports.get(fn.file, {})
            if isinstance(node.func, ast.Name):
                name = node.func.id
                candidates |= by_name.get((fn.file, name), set())
                imported = bindings.get(name)
                if imported:
                    module, _, member = imported.rpartition('.')
                    candidates |= by_name.get((module, member), set())
                    if not candidates and module not in modules:
                        call.resolution = 'external'
                if not candidates and name in dir(__builtins__):
                    call.resolution = 'external'
            elif isinstance(node.func, ast.Attribute):
                base = node.func.value
                if isinstance(base, ast.Name):
                    if base.id in ('self', 'cls') and '.' in fn.name:
                        cls = fn.name.rsplit('.', 1)[0]
                        candidates |= by_name.get((fn.file, cls + '.' + node.func.attr), set())
                    else:
                        module = bindings.get(base.id, base.id)
                        candidates |= by_name.get((module, node.func.attr), set())
                        if not candidates and base.id in bindings and module not in modules:
                            call.resolution = 'external'
            # Classify familiar operations without claiming dynamic type resolution.
            builtin_names = set(dir(builtins))
            routine_methods = {'append', 'extend', 'insert', 'pop', 'clear', 'remove',
                               'get', 'setdefault', 'update', 'items', 'keys', 'values',
                               'add', 'discard', 'sort', 'copy', 'split', 'rsplit',
                               'join', 'strip', 'rstrip', 'lstrip', 'startswith',
                               'endswith', 'lower', 'upper', 'replace', 'format',
                               'read', 'write', 'close', 'resolve', 'relative_to',
                               'as_posix', 'with_suffix', 'is_file', 'mkdir',
                               'write_text', 'stat', 'bind', 'pack', 'grid'}
            if not candidates and isinstance(node.func, ast.Name):
                if node.func.id in builtin_names:
                    call.resolution = 'external'
                    call.reason = 'Python builtin'
                elif (fn.file + '::' + node.func.id) in result.functions:
                    pass
                elif any(other.file == fn.file and other.name == node.func.id
                         for other in result.functions.values()):
                    call.resolution = 'unresolved'
                elif any(isinstance(n, ast.ClassDef) and n.name == node.func.id
                         for n in trees.get(fn.file, ast.Module(body=[], type_ignores=[])).body):
                    call.resolution = 'external'
                    call.reason = 'local class construction (method dispatch not analyzed)'
            if not candidates and isinstance(node.func, ast.Attribute):
                if node.func.attr in routine_methods:
                    call.resolution = 'external'
                    call.reason = 'common method; receiver type not analyzed'
            if expr in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__'):
                call.resolution = 'unresolved'
                call.reason = 'dynamic operation (not statically analyzed)'
            if len(candidates) == 1:
                call.callee = next(iter(candidates))
                call.resolution = 'resolved'
            elif len(candidates) > 1:
                call.resolution = 'ambiguous'
                call.reason = 'multiple candidate definitions'
            elif call.resolution == 'unresolved':
                call.reason = 'dynamic or indirect call; target not proven'
            fn.calls.append(call)
            result.calls.append(call)
    return result


def render_analysis(result, sections, files=None):
    """Compact output by default; detail section exposes every recorded call."""
    from collections import Counter
    files = set(files) if files is not None else None
    funcs = [f for f in result.functions.values() if files is None or f.file in files]
    calls = [c for c in result.calls if files is None or c.file in files]
    detail = 'detail' in sections
    reverse = defaultdict(list)
    for c in result.calls:
        if c.callee:
            reverse[c.callee].append(c)

    def grouped(items, key):
        counts = Counter(key(c) for c in items)
        return [f'`{name}`' + (f' ({n}箇所)' if n > 1 else '')
                for name, n in sorted(counts.items())]

    def noteworthy(c):
        return c.resolution == 'ambiguous' or (
            c.resolution == 'unresolved' and (
                c.expression in ('getattr', 'setattr', 'delattr', 'eval', 'exec', '__import__')
                or c.expression.startswith('getattr(')
                or ('.' not in c.expression and c.expression not in dir(builtins))
            )
        )

    out = []
    if 'callgraph' in sections:
        out += ['## Call Graph', '',
                '> 通常表示はプロジェクト内で解決できた呼び出しのみ。実行順序は保証しません。', '']
        for f in funcs:
            visible = f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']
            if not visible and not detail:
                continue
            out.append('### `' + f.id + '`')
            out += [f'- L{c.line}:{c.column} [{c.order}] `{c.expression}()` → '
                    f'`{c.callee or c.resolution}` ({c.resolution})'
                    for c in visible] or ['- 呼び出しなし']
            out.append('')
    if 'reverse' in sections:
        out += ['## Reverse Call Graph', '']
        for f in funcs:
            refs = reverse[f.id]
            if not refs and not detail:
                continue
            out.append('### `' + f.id + '`')
            out += ['- ' + x for x in grouped(refs, lambda c: c.caller)] or ['- 呼び出し元なし']
            out.append('')
    if 'summary' in sections:
        out += ['## Function Summary', '']
        for f in funcs:
            out += [f'### `{f.id}`', f'- Location: `{f.file}:{f.line}`',
                    '- Inputs: ' + (', '.join('`'+p+'`' for p in f.params) or '(なし)'),
                    '- Processing:']
            out += ['  - ' + x.strip() for x in f.outline[:15]] or ['  - (なし)']
            if len(f.outline) > 15:
                out.append(f'  - … 残り{len(f.outline)-15}行はExecution Outlineを参照')
            relevant = f.calls if detail else [c for c in f.calls if c.resolution == 'resolved']
            out += ['- Output: ' + (', '.join('`'+r+'`' for r in f.returns) or '(明示的returnなし)'),
                    '- Calls: ' + (', '.join(grouped(relevant, lambda c: c.callee or c.expression)) or '(なし)'),
                    '- Called by: ' + (', '.join(grouped(reverse[f.id], lambda c: c.caller)) or '(解析対象内になし)'), '']
    if 'execution' in sections:
        out += ['## Execution Outline', '', '> 構文上の制御構造であり、実行トレースではありません。', '']
        for f in funcs:
            out += [f'### `{f.id}`', '```text'] + (f.outline or ['(empty)']) + ['```', '']
    if 'dataflow' in sections:
        out += ['## Simple DFG', '', '> 局所的な代入・返却のみ。副作用と分岐をまたぐ定義元は未解析です。', '']
        for f in funcs:
            out.append(f'### `{f.id}`')
            out += [f'- Input: `{p}`' for p in f.params]
            out += [f'- L{line}: `{src}` → `{dst}`' + (' [conditional]' if cond else '')
                    for line, src, dst, cond in f.flows] or ['- 代入・returnなし']
            out.append('')
    if 'unresolved' in sections:
        out += ['## Unresolved References', '',
                '> 通常表示は動的操作・間接呼び出し・曖昧な候補のみ。未表示の呼び出しも内部には保持します。', '']
        relevant = [c for c in calls if c.resolution in ('unresolved', 'ambiguous')]
        if not detail:
            relevant = [c for c in relevant if noteworthy(c)]
        out += [f'- `{c.caller}` L{c.line}: `{c.expression}()` [{c.resolution}] {c.reason}'
                for c in relevant] or ['- なし']
        out.append('')
    if detail:
        out += ['## 詳細呼び出し一覧', '',
                '> すべての呼び出し候補。externalは外部・一般的な操作を含みます。', '']
        out += [f'- `{c.caller}` L{c.line}: `{c.expression}()` → '
                f'`{c.callee or c.resolution}` [{c.resolution}] {c.reason}' for c in calls] or ['- なし']
        out.append('')
    if result.errors:
        out += ['## 解析上の注意', ''] + [f'- `{p}`: {e}' for p, e in sorted(result.errors.items())] + ['']
    return '\n'.join(out)
