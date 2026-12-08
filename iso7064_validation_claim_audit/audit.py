"""Inspect documentation and Python syntax without executing repository code."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import sys

from .phrases import ISO7064VALIDATION, NOISO7064VALIDATION, GENERIC_NAMES, README_PROSE_BAN

MODULES = ('stdnum.iso7064.mod_11_2', 'stdnum.iso7064.mod_11_10', 'stdnum.iso7064.mod_37_2', 'stdnum.iso7064.mod_37_36', 'stdnum.iso7064.mod_97_10')
ROUTES = tuple(module + '.' + func for module in MODULES for func in ('validate', 'is_valid'))


def normalize(text):
    return ' '.join(text.lower().replace("n't", ' not').replace('-', ' ').split())


def claims(text):
    text = normalize(text)
    found = []
    for phrases in (NOISO7064VALIDATION, ISO7064VALIDATION):
        hit = False
        for phrase in sorted(phrases, key=lambda p: (-len(p), p)):
            pattern = r'(?<!\w)' + re.escape(phrase) + r'(?!\w)'
            text, count = re.subn(pattern, lambda m: ' ' * len(m.group()), text)
            hit = hit or count > 0
        found.append(hit)
    return found[1], found[0]


def prose(text):
    output = []
    active = None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if active is None:
            if marker:
                active = marker.group(1)
                output.append('')
            else:
                output.append(line)
        elif marker and marker.group(1)[0] == active[0] and len(marker.group(1)) >= len(active) and not line[marker.end():].strip():
            active = None
    return '\n'.join(output)


def _names(node):
    return [item.id for item in ast.walk(node) if isinstance(item, ast.Name)]


def _contains_target(node, targets):
    return any(name in targets for name in _names(node))


def _is_product(node, running):
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Mult):
        return False
    left, right = node.left, node.right
    if isinstance(left, ast.Constant) and left.value == 2 and isinstance(right, ast.Name) and right.id == running:
        return True
    if isinstance(right, ast.Constant) and right.value == 2 and isinstance(left, ast.Name) and left.id == running:
        return True
    return False


def _is_or_value(node, running, value):
    if not isinstance(node, ast.BoolOp) or not isinstance(node.op, ast.Or) or len(node.values) != 2:
        return False
    first, second = node.values
    if not isinstance(first, ast.Name) or first.id != running:
        return False
    if isinstance(value, str):
        return isinstance(second, ast.Name) and second.id == value
    return isinstance(second, ast.Constant) and second.value == value


def _is_product_or(node, running, value):
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Mult):
        return False
    left, right = node.left, node.right
    if isinstance(left, ast.Constant) and left.value == 2 and _is_or_value(right, running, value):
        return True
    if isinstance(right, ast.Constant) and right.value == 2 and _is_or_value(left, running, value):
        return True
    return False


def _is_index_call(node, targets):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'index' and _contains_target(node, targets)


def _is_int36_call(node, targets):
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.func.id != 'int':
        return False
    if len(node.args) == 2 and isinstance(node.args[1], ast.Constant) and node.args[1].value == 36:
        return _contains_target(node.args[0], targets)
    if node.args:
        for keyword in node.keywords:
            if keyword.arg == 'base' and isinstance(keyword.value, ast.Constant) and keyword.value.value == 36:
                return _contains_target(node.args[0], targets)
    return False


def _is_int36_any(node):
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.func.id != 'int':
        return False
    if len(node.args) == 2 and isinstance(node.args[1], ast.Constant) and node.args[1].value == 36:
        return True
    if node.args:
        for keyword in node.keywords:
            if keyword.arg == 'base' and isinstance(keyword.value, ast.Constant) and keyword.value.value == 36:
                return True
    return False


def _mod_11_2(value, running, targets):
    if not isinstance(value, ast.BinOp) or not isinstance(value.op, ast.Mod):
        return False
    if not isinstance(value.right, ast.Constant) or value.right.value != 11:
        return False
    inner = value.left
    if not isinstance(inner, ast.BinOp) or not isinstance(inner.op, ast.Add):
        return False
    first, second = inner.left, inner.right
    if _is_product(first, running):
        return _contains_target(second, targets) and not (isinstance(second, ast.Name) and second.id == running)
    if _is_product(second, running):
        return _contains_target(first, targets) and not (isinstance(first, ast.Name) and first.id == running)
    return False


def _mod_11_10(value, running, targets):
    if not isinstance(value, ast.BinOp) or not isinstance(value.op, ast.Mod):
        return False
    if not isinstance(value.right, ast.Constant) or value.right.value != 10:
        return False
    inner = value.left
    if not isinstance(inner, ast.BinOp) or not isinstance(inner.op, ast.Add):
        return False
    first, second = inner.left, inner.right
    for side, other in ((first, second), (second, first)):
        if isinstance(side, ast.BinOp) and isinstance(side.op, ast.Mod):
            if isinstance(side.right, ast.Constant) and side.right.value == 11 and _is_product_or(side.left, running, 10):
                return _contains_target(other, targets)
    return False


def _mod_37_2(value, running, targets):
    if not isinstance(value, ast.BinOp) or not isinstance(value.op, ast.Mod):
        return False
    if not isinstance(value.right, ast.Constant) or value.right.value != 37:
        return False
    inner = value.left
    if not isinstance(inner, ast.BinOp) or not isinstance(inner.op, ast.Add):
        return False
    first, second = inner.left, inner.right
    if _is_product(first, running):
        return _is_index_call(second, targets)
    if _is_product(second, running):
        return _is_index_call(first, targets)
    return False


def _modulus_token(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Constant) and node.value == 36:
        return 36
    return None


def _is_modulus_plus_one(node, token):
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Add):
        return False
    if not isinstance(node.right, ast.Constant) or node.right.value != 1:
        return False
    if isinstance(token, str):
        return isinstance(node.left, ast.Name) and node.left.id == token
    return isinstance(node.left, ast.Constant) and node.left.value == token


def _mod_37_36(value, running, targets):
    if not isinstance(value, ast.BinOp) or not isinstance(value.op, ast.Mod):
        return None
    token = _modulus_token(value.right)
    if token is None:
        return None
    inner = value.left
    if not isinstance(inner, ast.BinOp) or not isinstance(inner.op, ast.Add):
        return None
    first, second = inner.left, inner.right
    for side, other in ((first, second), (second, first)):
        if isinstance(side, ast.BinOp) and isinstance(side.op, ast.Mod) and _is_modulus_plus_one(side.right, token):
            if _is_product_or(side.left, running, token) and _is_index_call(other, targets):
                return token
    return None


def _is_36_product(node, running):
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Mult):
        return False
    left, right = node.left, node.right
    if isinstance(left, ast.Constant) and left.value == 36 and isinstance(right, ast.Name) and right.id == running:
        return True
    if isinstance(right, ast.Constant) and right.value == 36 and isinstance(left, ast.Name) and left.id == running:
        return True
    return False


def _mod_97_10(value, running, targets):
    node = value
    wrapped = False
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod) and isinstance(node.right, ast.Constant) and node.right.value == 97:
        wrapped = True
        node = node.left
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Add):
        return None
    first, second = node.left, node.right
    for side, other in ((first, second), (second, first)):
        if _is_36_product(side, running) and _is_int36_call(other, targets):
            return wrapped
    return None


def _initialized(tree, running, start):
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id == running:
            value = node.value
            if isinstance(start, int) and isinstance(value, ast.Constant) and value.value == start:
                return True
            if isinstance(start, tuple) and start[0] == 'floordiv':
                token = start[1]
                if isinstance(value, ast.BinOp) and isinstance(value.op, ast.FloorDiv) and isinstance(value.right, ast.Constant) and value.right.value == 2:
                    if isinstance(token, str) and isinstance(value.left, ast.Name) and value.left.id == token:
                        return True
                    if isinstance(token, int) and isinstance(value.left, ast.Constant) and value.left.value == token:
                        return True
    return False


def _compared_to_one(tree, running):
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare) and isinstance(node.left, ast.Name) and node.left.id == running:
            if any(isinstance(op, ast.Eq) for op in node.ops) and any(isinstance(item, ast.Constant) and item.value == 1 for item in node.comparators):
                return True
    return False


def _compared_mod97(tree, running):
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            if any(isinstance(op, ast.Eq) for op in node.ops) and any(isinstance(item, ast.Constant) and item.value == 1 for item in node.comparators):
                left = node.left
                if isinstance(left, ast.BinOp) and isinstance(left.op, ast.Mod) and isinstance(left.right, ast.Constant) and left.right.value == 97:
                    if isinstance(left.left, ast.Name) and left.left.id == running:
                        return True
                    if _is_int36_any(left.left):
                        return True
    return False


def _mod97_whole_number(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            if any(isinstance(op, ast.Eq) for op in node.ops) and any(isinstance(item, ast.Constant) and item.value == 1 for item in node.comparators):
                left = node.left
                if isinstance(left, ast.BinOp) and isinstance(left.op, ast.Mod) and isinstance(left.right, ast.Constant) and left.right.value == 97:
                    if _is_int36_any(left.left):
                        return True
    return False


def _reversed_iter(node):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'reversed':
        return True
    if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Slice):
        step = node.slice.step
        if isinstance(step, ast.Constant) and isinstance(step.value, int) and step.value < 0:
            return True
        if isinstance(step, ast.UnaryOp) and isinstance(step.op, ast.USub) and isinstance(step.operand, ast.Constant):
            return True
    return False


def _hand_rolled(tree):
    if _mod97_whole_number(tree):
        return True
    for loop in (item for item in ast.walk(tree) if isinstance(item, ast.For)):
        if any(_reversed_iter(item) for item in ast.walk(loop.iter)):
            continue
        targets = {item.id for item in ast.walk(loop.target) if isinstance(item, ast.Name)}
        for assignment in (item for item in ast.walk(loop) if isinstance(item, ast.Assign)):
            if len(assignment.targets) != 1 or not isinstance(assignment.targets[0], ast.Name):
                continue
            running = assignment.targets[0].id
            value = assignment.value
            if _mod_11_2(value, running, targets):
                if _initialized(tree, running, 0) and _compared_to_one(tree, running):
                    return True
            elif _mod_11_10(value, running, targets):
                if _initialized(tree, running, 5) and _compared_to_one(tree, running):
                    return True
            elif _mod_37_2(value, running, targets):
                if _initialized(tree, running, 0) and _compared_to_one(tree, running):
                    return True
            else:
                token = _mod_37_36(value, running, targets)
                if token is not None:
                    started = _initialized(tree, running, 18) or _initialized(tree, running, ('floordiv', token))
                    if started and _compared_to_one(tree, running):
                        return True
                    continue
                wrapped = _mod_97_10(value, running, targets)
                if wrapped is not None:
                    if not _initialized(tree, running, 0):
                        continue
                    if _compared_mod97(tree, running):
                        return True
                    if wrapped and _compared_to_one(tree, running):
                        return True
    return False


def evidence(source):
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return False
    imports = {}
    definitions = set()
    bindings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions.add(node.name)
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.asname or alias.name.split('.')[0]
                imports[name] = alias.name if alias.asname else alias.name.split('.')[0]
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            for alias in node.names:
                if alias.name != '*':
                    imports[alias.asname or alias.name] = node.module + '.' + alias.name
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.NamedExpr)):
            targets = [node.target]
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            targets = [item.optional_vars for item in node.items if item.optional_vars]
        for target in targets:
            bindings.update(n.id for n in ast.walk(target) if isinstance(n, ast.Name))
    shadows = definitions | bindings
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if isinstance(func, ast.Name) and func.id not in shadows:
            route = imports.get(func.id, '')
            name = route.rsplit('.', 1)[-1]
            if name not in definitions and (route in ROUTES or ('.' in route and name in GENERIC_NAMES)):
                return True
        elif isinstance(func, ast.Attribute) and func.attr not in definitions:
            base = func.value
            parts = []
            while isinstance(base, ast.Attribute):
                parts.insert(0, base.attr)
                base = base.value
            if isinstance(base, ast.Name):
                if base.id in imports and base.id in shadows:
                    continue
                route = '.'.join([imports.get(base.id, '')] + parts).strip('.')
            else:
                route = ''
            if func.attr in GENERIC_NAMES:
                return True
            if route in MODULES and func.attr in ('validate', 'is_valid'):
                return True
    return _hand_rolled(tree)


def audit(root, ignore=()):
    root = Path(root)
    if root.is_symlink() or not root.is_dir() or not os.access(root, os.R_OK | os.X_OK):
        raise OSError('invalid or unreadable directory: ' + str(root))
    positive = negative = production = testing = False
    documents, sources = [], []
    def raise_error(error):
        raise error
    def ignored(path):
        return any(path.startswith(prefix) for prefix in ignore)
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=raise_error):
        base = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (base / d).is_symlink() and not ignored((base / d).relative_to(root).as_posix()))
        for name in sorted(files):
            path = base / name
            rel = path.relative_to(root)
            if path.is_symlink() or ignored(rel.as_posix()):
                continue
            parts = rel.parts
            if (len(parts) == 1 and name == 'README.md') or (name.endswith('.md') and 'docs' in parts[:-1]):
                documents.append(rel.as_posix())
                for paragraph in re.split(r'\n\s*\n', prose(path.read_text(encoding='utf-8'))):
                    yes, no = claims(paragraph)
                    positive = positive or yes
                    negative = negative or no
            elif name.endswith('.py'):
                sources.append(rel.as_posix())
                if any(p in ('fixtures', 'docs', 'examples') for p in parts[:-1]):
                    continue
                is_test = 'tests' in parts[:-1] or name.startswith('test_') or name.endswith('_test.py')
                found = evidence(path.read_text(encoding='utf-8'))
                if is_test:
                    testing = testing or found
                else:
                    production = production or found
    findings = []
    if positive and not production:
        findings.append({'id': 'documented-iso7064-validation-claim-false', 'severity': 'MEDIUM' if testing else 'HIGH', 'message': 'Evidence occurs only in tests.' if testing else 'No production evidence found.'})
    if negative and production:
        findings.append({'id': 'documented-no-iso7064-validation-claim-false', 'severity': 'HIGH', 'message': 'Production evidence contradicts the negative claim.'})
    return {'findings': findings, 'production_evidence': production, 'test_evidence': testing, 'documents': documents, 'source_files': sources}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, self.prog + ': error: ' + message + '\n')


def main(argv=None):
    parser = Parser(prog='iso7064-validation-claim-audit')
    parser.add_argument('--version', action='version', version='0.1.0')
    sub = parser.add_subparsers(dest='command', required=True, parser_class=Parser)
    command = sub.add_parser('audit')
    command.add_argument('repo', nargs='?', default='.')
    command.add_argument('--json', action='store_true')
    command.add_argument('--verbose', action='store_true')
    command.add_argument('--ignore', action='append', default=[])
    command.add_argument('--fail-on', choices=('high', 'medium'), default='high')
    args = parser.parse_args(argv)
    try:
        result = audit(args.repo, args.ignore)
    except (OSError, UnicodeError) as exc:
        print('error: ' + str(exc), file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for item in result['findings']:
            print(item['severity'] + ' ' + item['id'] + ': ' + item['message'])
        if not result['findings']:
            print('PASS')
        if args.verbose:
            print('Documents: ' + str(len(result['documents'])) + '; Python files: ' + str(len(result['source_files'])))
    return 2 if any(item['severity'] == 'HIGH' or args.fail_on == 'medium' for item in result['findings']) else 0
