from app.static_analysis import javascript_adapter, python_adapter, run_static_analysis


def test_python_adapter_normalizes_eval_finding() -> None:
    findings = python_adapter("+++ b/app.py\n+value = eval(user_input)")
    assert findings[0].tool == "python-static"
    assert findings[0].severity == "high"
    assert findings[0].file_path == "app.py"


def test_javascript_adapter_detects_console_logging() -> None:
    findings = javascript_adapter("+++ b/src/App.tsx\n+console.log(value)")
    assert findings[0].category == "quality"
    assert findings[0].file_path == "src/App.tsx"


def test_static_analysis_combines_language_adapters() -> None:
    diff = "+++ b/app.py\n+print('debug')\n+++ b/src/App.tsx\n+console.log('debug')"
    findings = run_static_analysis(diff)
    assert {finding.tool for finding in findings} == {"python-static", "javascript-static"}
