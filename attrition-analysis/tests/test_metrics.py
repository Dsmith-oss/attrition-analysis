import pandas as pd
from src.metrics import attrition_rate, attrition_by_department, satisfaction_summary


def test_attrition_rate_returns_expected_percent():
    df = pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4],
            "department": ["Sales", "Sales", "HR", "HR"],
            "attrition": ["Yes", "No", "No", "Yes"],
        }
    )
    assert attrition_rate(df) == 50.0


def test_attrition_by_department_returns_expected_columns():
    df = pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4],
            "department": ["Sales", "Sales", "HR", "HR"],
            "attrition": ["Yes", "No", "No", "Yes"],
        }
    )
    result = attrition_by_department(df)
    assert list(result.columns) == ["department", "employees", "leavers", "attrition_rate"]


def test_satisfaction_summary_uses_group_size_for_attrition_rate():
    df = pd.DataFrame(
        {
            "employee_id": [1, 2, 3, 4],
            "job_satisfaction": [1, 1, 2, 2],
            "attrition": ["Yes", "Yes", "Yes", "No"],
        }
    )

    result = satisfaction_summary(df)

    assert result["attrition_rate"].tolist() == [100.0, 50.0]


def test_attrition_rate_returns_zero_for_empty_dataframe():
    df = pd.DataFrame({"employee_id": [], "department": [], "attrition": []})

    assert attrition_rate(df) == 0.0


def test_satisfaction_summary_returns_empty_dataframe_for_empty_input():
    df = pd.DataFrame({"employee_id": [], "job_satisfaction": [], "attrition": []})

    result = satisfaction_summary(df)

    assert list(result.columns) == ["job_satisfaction", "total_employees", "leavers", "attrition_rate"]
    assert result.empty
