from copy import deepcopy

# -------------------------------------------------------
# Unification Functions
# -------------------------------------------------------

def is_variable(x):
    """Check if x is a variable (starts with lowercase)."""
    return isinstance(x, str) and x[0].islower()

def unify(x, y, theta=None):
    """Unify two literals x and y with substitution theta."""
    if theta is None:
        theta = {}
    if theta is False:
        return False
    if x == y:
        return theta
    elif is_variable(x):
        return unify_var(x, y, theta)
    elif is_variable(y):
        return unify_var(y, x, theta)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
        for xi, yi in zip(x, y):
            theta = unify(xi, yi, theta)
            if theta is False:
                return False
        return theta
    else:
        return False

def unify_var(var, x, theta):
    """Unify a variable with another term."""
    if var in theta:
        return unify(theta[var], x, theta)
    elif x in theta:
        return unify(var, theta[x], theta)
    else:
        theta[var] = x
        return theta

# -------------------------------------------------------
# CNF and Clause Operations
# -------------------------------------------------------

def negate(predicate):
    """Negate a literal."""
    return predicate[1:] if predicate.startswith('~') else '~' + predicate

def parse_predicate(literal):
    """Convert 'P(a,b)' into ['P', 'a', 'b']"""
    name, args = literal.replace('~', '').split('(')
    args = args.replace(')', '').split(',') if '(' in literal else []
    return [name.strip()] + [a.strip() for a in args]

def apply_subst(literal, theta):
    """Apply a substitution theta to a literal."""
    neg = literal.startswith('~')
    pred = parse_predicate(literal)
    new_args = [theta.get(arg, arg) for arg in pred[1:]]
    new_lit = f"{pred[0]}({', '.join(new_args)})" if new_args else pred[0]
    return '~' + new_lit if neg else new_lit

# -------------------------------------------------------
# Resolution
# -------------------------------------------------------

def resolve(ci, cj):
    """Try to resolve two clauses."""
    resolvents = []
    for di in ci:
        for dj in cj:
            if di == negate(dj):  # simple complement check
                new_clause = list((set(ci) - {di}) | (set(cj) - {dj}))
                resolvents.append(new_clause)
    return resolvents

def resolution(KB, query):
    """Resolution refutation algorithm."""
    clauses = deepcopy(KB)
    negated_query = [negate(query)]
    clauses.append(negated_query)
    print(f"Negated Query Added: {negated_query}\n")

    new = set()

    while True:
        n = len(clauses)
        pairs = [(clauses[i], clauses[j]) for i in range(n) for j in range(i + 1, n)]

        for (ci, cj) in pairs:
            resolvents = resolve(ci, cj)
            for res in resolvents:
                print(f"Resolving {ci} and {cj} => {res}")
                if not res:
                    print("\n✅ Empty clause derived! Query is TRUE.")
                    return True
                new.add(tuple(sorted(res)))

        # No progress → fail
        if all(list(c) in clauses for c in new):
            print("\n❌ No new clauses. Query cannot be proved.")
            return False

        for c in new:
            c_list = list(c)
            if c_list not in clauses:
                clauses.append(c_list)

# -------------------------------------------------------
# Example Knowledge Base
# -------------------------------------------------------

KB = [
    ["Human(Socrates)"],             # Fact: Socrates is Human
    ["~Human(x)", "Mortal(x)"]       # Rule: All Humans are Mortal
]

query = "Mortal(Socrates)"

print("Knowledge Base (CNF Form):")
for c in KB:
    print("  ", c)

print("\n--- Resolution Proof ---")
result = resolution(KB, query)

print("\nQuery:", query)
print("Proved by Resolution? ", result)

