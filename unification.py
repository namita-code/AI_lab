def is_variable(x):
    """Check if x is a variable (lowercase string)."""
    return isinstance(x, str) and x[0].islower()


def is_compound(x):
    """Check if x is a compound expression like P(a, b)."""
    return isinstance(x, tuple) and len(x) > 1


def occur_check(var, x, theta):
    """Prevent infinite loops like x = f(x)."""
    if var == x:
        return True
    elif is_variable(x) and x in theta:
        return occur_check(var, theta[x], theta)
    elif is_compound(x):
        return any(occur_check(var, arg, theta) for arg in x[1:])
    return False


def unify_var(var, x, theta):
    """Unify a variable with another term."""
    if var in theta:
        return unify(theta[var], x, theta)
    elif x in theta:
        return unify(var, theta[x], theta)
    elif occur_check(var, x, theta):
        return False
    else:
        theta[var] = x
        return theta


def unify(x, y, theta=None):
    """Unify two FOL expressions and return the substitution (theta)."""
    if theta is None:
        theta = {}
    elif theta is False:
        return False

    if x == y:
        return theta
    elif is_variable(x):
        return unify_var(x, y, theta)
    elif is_variable(y):
        return unify_var(y, x, theta)
    elif is_compound(x) and is_compound(y) and x[0] == y[0]:
        return unify(x[1:], y[1:], unify(x[0], y[0], theta))
    elif isinstance(x, (list, tuple)) and isinstance(y, (list, tuple)) and len(x) == len(y):
        for xi, yi in zip(x, y):
            theta = unify(xi, yi, theta)
            if theta is False:
                return False
        return theta
    else:
        return False


# --- Example Usage ---

x = ('Knows', 'John', 'x')
y = ('Knows', 'John', 'Mary')

result = unify(x, y)
print("Unification Result:", result)

# Another example with nested structures
expr1 = ('Loves', 'x', ('Mother', 'x'))
expr2 = ('Loves', 'John', ('Mother', 'John'))

print("Unification Result 2:", unify(expr1, expr2))
