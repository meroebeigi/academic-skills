"""Deterministic scoring of AI-assessed evidence; not admission odds."""
WEIGHTS = {'research':30,'academic':25,'technical':20,'experience':15,'other':10}

def score(evidence, minimum_coverage=80):
    known = [(w,evidence.get(k)) for k,w in WEIGHTS.items() if evidence.get(k) is not None]
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not 0 <= v <= 1 for w,v in known):
        raise ValueError('Alignment must be between 0 and 1 or null')
    coverage = sum(w for w,v in known)
    value = round(100*sum(w*v for w,v in known)/coverage,2) if coverage else None
    return {'score':value if coverage >= minimum_coverage else None,'provisional_score':value if coverage < minimum_coverage else None,'coverage':coverage}
