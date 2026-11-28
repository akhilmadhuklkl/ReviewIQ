from dataclasses import dataclass
import re


@dataclass(frozen=True)
class StaticAnalysisFinding:
    tool: str
    category: str
    severity: str
    title: str
    file_path: str
    evidence: str
    recommendation: str


def _changed_files(diff: str) -> list[tuple[str, str]]:
    files: list[tuple[str, str]] = []
    current = "unknown"
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            files.append((current, line[1:]))
    return files


def python_adapter(diff: str) -> list[StaticAnalysisFinding]:
    findings: list[StaticAnalysisFinding] = []
    for path, line in _changed_files(diff):
        if not path.endswith(".py"):
            continue
        if re.search(r"\beval\s*\(", line):
            findings.append(StaticAnalysisFinding("python-static", "security", "high", "Dynamic eval usage", path, line.strip(), "Avoid eval; parse and validate input with an explicit safe representation."))
        if re.search(r"\bprint\s*\(", line):
            findings.append(StaticAnalysisFinding("python-static", "quality", "low", "Direct print statement", path, line.strip(), "Use structured application logging instead of direct stdout output."))
    return findings


def javascript_adapter(diff: str) -> list[StaticAnalysisFinding]:
    findings: list[StaticAnalysisFinding] = []
    for path, line in _changed_files(diff):
        if not path.endswith((".js", ".jsx", ".ts", ".tsx")):
            continue
        if re.search(r"\beval\s*\(", line):
            findings.append(StaticAnalysisFinding("javascript-static", "security", "high", "Dynamic eval usage", path, line.strip(), "Avoid eval and use a constrained parser or explicit dispatch."))
        if "console.log(" in line:
            findings.append(StaticAnalysisFinding("javascript-static", "quality", "low", "Console logging in application code", path, line.strip(), "Use the application logging abstraction or remove debug output."))
    return findings


def run_static_analysis(diff: str) -> list[StaticAnalysisFinding]:
    findings: list[StaticAnalysisFinding] = []
    for adapter in (python_adapter, javascript_adapter):
        findings.extend(adapter(diff))
    return findings
