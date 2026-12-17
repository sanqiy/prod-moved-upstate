"""Three-word outage alert with a euphemism doing the heavy lifting."""
import os

ALERT = "Deploy Went Fine (the database now lives on a farm upstate)"


def emit(text):
    path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    except OSError:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(text + "\n")


if __name__ == "__main__":
    headline = ALERT.split(" (")[0]
    assert len(headline.split()) == 3, headline
    assert len(ALERT) <= 140, len(ALERT)
    emit(ALERT)
