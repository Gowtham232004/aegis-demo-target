import os
import random


def test_sample() -> None:
    random.seed(int(os.environ.get("GITHUB_RUN_ATTEMPT", "1")))
    assert random.random() > 0.9
