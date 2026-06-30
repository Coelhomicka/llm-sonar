from app.sandbox.limits import SandboxLimits
from app.sandbox.runner import UnsafeLocalPytestRunner


def test_local_runner_executes_pytest():
    result = UnsafeLocalPytestRunner().run(
        "def add(a,b):\n    return a+b\n",
        "from solution import add\n\ndef test_add():\n    assert add(1,2) == 3\n",
        SandboxLimits(timeout_seconds=5),
    )
    assert result.tests_passed == 1
    assert result.tests_total == 1


def test_local_runner_counts_failed_tests():
    result = UnsafeLocalPytestRunner().run(
        "def add(a,b):\n    return a-b\n",
        "from solution import add\n\ndef test_add():\n    assert add(1,2) == 3\n",
        SandboxLimits(timeout_seconds=5),
    )
    assert result.tests_passed == 0
    assert result.tests_total == 1
    assert result.success is False
