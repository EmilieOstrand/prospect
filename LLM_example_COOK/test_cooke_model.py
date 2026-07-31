from pathlib import Path

from src.io_utils import load_json, answers_json_to_frame
from src.cooke_classical_model import experts_from_long_dataframe, CookeClassicalModel


def test_demo_pipeline_scores():
    root = Path(__file__).resolve().parent
    questions = load_json(root / "data" / "questions.json")
    answers = load_json(root / "data" / "demo_llm_answers.json")
    realizations_payload = load_json(root / "data" / "demo_seed_realizations.json")

    frame = answers_json_to_frame(answers)
    experts = experts_from_long_dataframe(frame)

    seed_ids = [q["item_id"] for q in questions["seed_questions"]]
    target_ids = [q["item_id"] for q in questions["target_questions"]]
    realizations = {row["item_id"]: float(row["value"]) for row in realizations_payload["realizations"]}

    model = CookeClassicalModel(experts, realizations, seed_ids, target_ids)
    scores = model.score_table(alpha=0.0)

    assert len(scores) == 3
    assert "statistical_accuracy" in scores.columns
    assert abs(scores["weight"].sum() - 1.0) < 1e-9


def test_decision_maker_summary_shape():
    root = Path(__file__).resolve().parent
    questions = load_json(root / "data" / "questions.json")
    answers = load_json(root / "data" / "demo_llm_answers.json")
    realizations_payload = load_json(root / "data" / "demo_seed_realizations.json")

    frame = answers_json_to_frame(answers)
    experts = experts_from_long_dataframe(frame)

    seed_ids = [q["item_id"] for q in questions["seed_questions"]]
    target_ids = [q["item_id"] for q in questions["target_questions"]]
    realizations = {row["item_id"]: float(row["value"]) for row in realizations_payload["realizations"]}

    model = CookeClassicalModel(experts, realizations, seed_ids, target_ids)
    w = model.weights(equal=True)
    dm = model.dm_summary(target_ids, w, "LLM EQ")

    assert len(dm) == len(target_ids)
    assert set(["item_id", "q05", "q50", "q95"]).issubset(set(dm.columns))
