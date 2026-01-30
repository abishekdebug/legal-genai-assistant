def split_clauses(text):
    clauses = text.split("\n")
    clean_clauses = []
    for c in clauses:
        if len(c.strip()) > 40:
            clean_clauses.append(c.strip())
    return clean_clauses
