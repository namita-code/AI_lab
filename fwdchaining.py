from copy import deepcopy
from itertools import product

# ---------------------------
#  Unification
# ---------------------------

def is_variable(x):
    return isinstance(x, str) and x[0].islower()

def unify(x, y, theta=None):
    """Unify two FOL expressions and return substitution theta."""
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
    if var in theta:
        return unify(theta[var], x, theta)
    elif x in theta:
        return unify(var, theta[x], theta)
    else:
        theta[var] = x
        return theta

# ---------------------------
#  Predicate Utilities
# ---------------------------

def parse_predicate(sentence):
    """Convert 'P(a,b)' -> ['P', 'a', 'b']"""
    name, args = sentence.split('(')
    args = args.replace(')', '').split(',')
    return [name.strip()] + [a.strip() for a in args]

def pred_to_str(pred):
    """Convert ['P','a','b'] -> 'P(a,b)'"""
    return f"{pred[0]}({', '.join(pred[1:])})"

def apply_subst(pred, theta):
    """Apply substitution {x: A} to ['P', 'x'] -> ['P', 'A']"""
    return [pred[0]] + [theta.get(arg, arg) for arg in pred[1:]]

# ---------------------------
#  Forward Chaining
# ---------------------------

def fol_fc_ask(KB, query):
    """Forward Chaining for FOL definite clauses with unification."""
    new = set()
    while True:
        new_inferred = set()
        for rule in KB:
            if '=>' in rule:
                premises, conclusion = rule.split('=>')
                premises = [p.strip() for p in premises.split('&')]
                conclusion = conclusion.strip()

                # Try to unify all premises with known facts
                matches = []
                for premise in premises:
                    matched_thetas = []
                    for fact in KB:
                        if '=>' not in fact:  # Only unify with atomic facts
                            theta = unify(parse_predicate(premise), parse_predicate(fact))
                            if theta:
                                matched_thetas.append(theta)
                    matches.append(matched_thetas)

                # Combine substitutions for all premises
                for combo in product(*matches):
                    theta = {}
                    for d in combo:
                        theta.update(d)
                    concl_pred = apply_subst(parse_predicate(conclusion), theta)
                    concl_str = pred_to_str(concl_pred)

                    if concl_str not in KB and concl_str not in new_inferred:
                        print(f"Inferred: {concl_str} using {theta}")
                        new_inferred.add(concl_str)
                        if concl_str == query:
                            return True
        if not new_inferred:
            return False
        KB.update(new_inferred)

# ---------------------------
#  Knowledge Base (Now TRUE)
# ---------------------------

KB = {
    # Facts
    "Human(Socrates)",
    "Man(Socrates)",
    "Greek(Socrates)",
    "Human(Plato)",
    "Greek(Plato)",
    # Rules
    "Human(x) => Mortal(x)",
    "Man(x) & Mortal(x) => Philosopher(x)",
    "Greek(x) & Philosopher(x) => Wise(x)"
}

query = "Wise(Socrates)"

print("\nKnowledge Base:")
for fact in KB:
    print("  ", fact)

print("\n--- Forward Chaining Process ---")
result = fol_fc_ask(deepcopy(KB), query)

print("\nQuery:", query)
print("Result:", result)

