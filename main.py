"""The houseplant's annual review: apologies excellent, light pending."""

import os

REVIEW = (
    "Exceeds expectations at apologizing, meets expectations at "
    "watering, and needs improvement: I have been 'getting more "
    "light soon' since March."
)
EDGE = 200


def appraise(review):
    assert 1 <= len(review) <= EDGE, len(review)
    assert "\n" not in review, "one appraisal, one line"
    assert "expectations" in review, "corporate vocabulary required"
    assert "March" in review, "the plant remembers the date"


def file_review():
    appraise(REVIEW)
    cabinet = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(cabinet, exist_ok=True)
    form = os.path.join(cabinet, "entry.txt")
    with open(form, "w", encoding="utf-8") as record:
        record.write(REVIEW)


if __name__ == "__main__":
    file_review()
