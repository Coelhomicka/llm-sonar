from app.model_lab.training.dataset_builder import infer_label


def test_infer_dataset_label():
    assert infer_label({"error_message": "Timeout expired"}) == "timeout"
    assert infer_label({"tests_total": 2, "tests_passed": 1}) == "partially_correct"
    assert (
        infer_label({"tests_total": 1, "tests_passed": 1, "final_score": 95}) == "correct_and_clean"
    )
