from dataclasses import dataclass


@dataclass(frozen=True)
class PublicReleaseGate:
    name: str
    passed: bool
    evidence: str


@dataclass(frozen=True)
class PublicReleasePlan:
    decision: str
    gates: tuple[PublicReleaseGate, ...]
    blockers: tuple[str, ...]


def build_public_release_plan(gates: list[PublicReleaseGate]) -> PublicReleasePlan:
    blockers = tuple(gate.name for gate in gates if not gate.passed)
    return PublicReleasePlan("go" if gates and not blockers else "no-go", tuple(gates), blockers)
