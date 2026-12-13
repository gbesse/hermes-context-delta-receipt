
def run(data):
    sides = []
    for label in ("saved","restored"):
        rows = data[label]
        if not isinstance(rows,list) or len(rows)>5000:
            raise ValueError("context")
        state = {}
        for row in rows:
            key, revision = row["section"],row["revision"]
            if not isinstance(key,str) or not key or key in state or type(revision) is not int or revision<0:
                raise ValueError("section")
            state[key] = revision
        sides.append(state)
    saved,restored=sides
    return {"missing":sorted(saved.keys()-restored.keys()),
            "new":sorted(restored.keys()-saved.keys()),
            "regressions":[dict(section=k,saved=saved[k],restored=restored[k]) for k in sorted(saved.keys()&restored.keys()) if restored[k]<saved[k]]}
