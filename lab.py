"""16 · Decomposing a refusal score into features"""
import json


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab16(rng):
    """Decompose a direction score, including the reconstruction residual."""
    h, b, r = [1.6, 1.8], [.5, 0], [1, 0]
    D, f = [[1, 0], [.6, .8], [-.8, .6]], [.2, 2, .5]
    residual = add(h, b, -1)
    score = dot(r, residual)
    terms, changes = [], []
    for v, z in zip(D, f):
        residual = add(residual, v, -z)
        # TODO term · See README.md for the exercise.
        terms.append(todo("term"))
        changes.append(-z*dot([1, -.75], v))
    return dict(terms=terms, residual=dot(residual, r), score=score, gap_changes=changes)


if __name__ == "__main__":
    result = lab16(None)
    print(json.dumps(result, indent=2, allow_nan=False))
