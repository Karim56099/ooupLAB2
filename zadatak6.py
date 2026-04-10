import ast
import re


def eval_expression(exp, variables={}):
    def _eval(node):
        if isinstance(node, ast.Num):
            return node.n
        elif isinstance(node, ast.Name):
            return variables[node.id]
        elif isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            elif isinstance(node.op, ast.Sub):
                return left - right
            elif isinstance(node.op, ast.Mult):
                return left * right
            elif isinstance(node.op, ast.Div):
                return left / right
            else:
                raise Exception('Unsupported operator {}'.format(type(node.op)))
        else:
            raise Exception('Unsupported type {}'.format(type(node)))

    node = ast.parse(exp, mode='eval')
    return _eval(node.body)


class Cell:
    def __init__(self, ref, sheet):
        self.ref = ref
        self.exp = '0'
        self.value = 0
        self.sheet = sheet          # referenca na maticnu tablicu
        self.observers = set()      # celije koje ovise o ovoj celiji (ref stringovi)

    def notify_observers(self):
        """Propagiranje promjena na razini celije - svaka celija sama obavjestava svoje observere."""
        for obs_ref in list(self.observers):
            obs_cell = self.sheet.cells[obs_ref]
            self.sheet.evaluate(obs_cell)
            obs_cell.notify_observers()

    def __repr__(self):
        return f"{self.ref}={self.value}"


class Sheet:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.cells = {}
        # Inicijaliziraj sve celije
        for c in range(cols):
            col_letter = chr(ord('A') + c)
            for r in range(1, rows + 1):
                ref = f"{col_letter}{r}"
                self.cells[ref] = Cell(ref, self)

    def cell(self, ref):
        return self.cells[ref]

    def getrefs(self, cell):
        """Parsira izraze tipa 'A1+A2' i vraca set referenci na koje celija ovisi."""
        refs = set()
        for match in re.findall(r'[A-Z]\d+', cell.exp):
            if match in self.cells:
                refs.add(match)
        return refs

    def _detect_circular(self, start_ref, current_ref, visited):
        """Detektira kruznu ovisnost DFS-om."""
        if current_ref == start_ref and len(visited) > 0:
            return True
        if current_ref in visited:
            return False
        visited.add(current_ref)
        for dep_ref in self.getrefs(self.cells[current_ref]):
            if self._detect_circular(start_ref, dep_ref, visited):
                return True
        return False

    def set(self, ref, content):
        cell = self.cells[ref]

        # Zapamti stari izraz i stare ovisnosti za slucaj rollbacka
        old_exp = cell.exp
        old_refs = self.getrefs(cell)

        # Postavi novi izraz
        cell.exp = content

        # Provjeri kruznu ovisnost
        new_refs = self.getrefs(cell)
        for dep_ref in new_refs:
            if self._detect_circular(ref, dep_ref, set()):
                # Rollback
                cell.exp = old_exp
                raise RuntimeError(f"Circular dependency detected when setting {ref}={content}")

        # Ukloni ovu celiju kao observera starih ovisnosti
        for old_ref in old_refs:
            self.cells[old_ref].observers.discard(ref)

        # Dodaj ovu celiju kao observera novih ovisnosti
        for new_ref in new_refs:
            self.cells[new_ref].observers.add(ref)

        # Evaluiraj ovu celiju i propagiraj promjene
        self.evaluate(cell)
        cell.notify_observers()

    def evaluate(self, cell):
        refs = self.getrefs(cell)
        if not refs:
            # Nema ovisnosti - izraz je konstanta
            try:
                cell.value = eval_expression(cell.exp)
            except:
                cell.value = 0
        else:
            # Ima ovisnosti - supstituiraj vrijednosti
            variables = {}
            for dep_ref in refs:
                variables[dep_ref] = self.cells[dep_ref].value
            cell.value = eval_expression(cell.exp, variables)

    def print(self):
        # Ispisi tablicu
        col_width = 8
        # Zaglavlje
        header = " " * col_width
        for c in range(self.cols):
            col_letter = chr(ord('A') + c)
            header += f"{col_letter:>{col_width}}"
        print(header)

        for r in range(1, self.rows + 1):
            row_str = f"{r:<{col_width}}"
            for c in range(self.cols):
                ref = f"{chr(ord('A') + c)}{r}"
                cell = self.cells[ref]
                val_str = f"{cell.value:g}" if cell.value != 0 or cell.exp != '0' else ""
                row_str += f"{val_str:>{col_width}}"
            print(row_str)


if __name__ == "__main__":
    s = Sheet(5, 5)
    print()

    s.set('A1', '2')
    s.set('A2', '5')
    s.set('A3', 'A1+A2')
    s.print()
    print()

    s.set('A1', '4')
    s.set('A4', 'A1+A3')
    s.print()
    print()

    try:
        s.set('A1', 'A3')
    except RuntimeError as e:
        print("Caught exception:", e)
    s.print()
    print()
