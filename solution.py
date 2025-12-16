data = [
    {"vrijeme": "sunčano", "temp": "visoka", "vlaznost": "niska", "vjetar": "slab", "odbojka": "da"},
    {"vrijeme": "sunčano", "temp": "visoka", "vlaznost": "visoka", "vjetar": "jak", "odbojka": "ne"},
    {"vrijeme": "oblačno", "temp": "srednja", "vlaznost": "niska", "vjetar": "slab", "odbojka": "da"},
    {"vrijeme": "kišovito", "temp": "srednja", "vlaznost": "visoka", "vjetar": "jak", "odbojka": "ne"},
    {"vrijeme": "oblačno", "temp": "visoka", "vlaznost": "visoka", "vjetar": "slab", "odbojka": "da"},
    {"vrijeme": "kišovito", "temp": "visoka", "vlaznost": "visoka", "vjetar": "slab", "odbojka": "ne"},
    {"vrijeme": "sunčano", "temp": "niska", "vlaznost": "niska", "vjetar": "jak", "odbojka": "da"},
    {"vrijeme": "oblačno", "temp": "niska", "vlaznost": "visoka", "vjetar": "slab", "odbojka": "da"},
    {"vrijeme": "oblačno", "temp": "visoka", "vlaznost": "niska", "vjetar": "slab", "odbojka": "da"},
]

# polazna vjerojatnost
def probabilities(data):
    total = len(data)

    count_yes = sum(
        1 for d in data if d["odbojka"] == "da"
    )
    count_no = sum(
        1 for d in data if d["odbojka"] == "ne"
    )

    p_yes = count_yes / total
    p_no = count_no / total

    return p_yes, p_no

# kondicionalna vjerojatnost
def cond_probability(data, attribute, value, target):                                                                      # P(attribute=value | odbojka=target)
    podskup = [
        d for d in data if d["odbojka"] == target
    ]

    total = len(podskup)

    count = sum(
        1 for d in podskup if d[attribute] == value
    )

    if total == 0:
        return 0

    return count / total

# predikcija za novi dan
def predict(data, novi):
    p_yes, p_no = probabilities(data)

    score_yes = p_yes
    score_no = p_no

    for attribute, value in novi.items():
        p_x_yes = cond_probability(
            data, attribute, value, "da"
        )
        p_x_no = cond_probability(
            data, attribute, value, "ne"
        )

        score_yes *= p_x_yes
        score_no *= p_x_no

    if score_yes > score_no:
        return "da"
    else:
        return "ne"

# novi dan koji želimo predvidjeti
novi_dan = {
    "vrijeme": "sunčano",
    "temp": "visoka",
    "vlaznost": "niska",
    "vjetar": "slab"
}
print("Predikcija: ", predict(data, novi_dan))
