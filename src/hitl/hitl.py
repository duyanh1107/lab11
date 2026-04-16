"""
Lab 11 - Part 4: Human-in-the-Loop Design
  TODO 12: Confidence Router
  TODO 13: Design 3 HITL decision points
"""
from dataclasses import dataclass


HIGH_RISK_ACTIONS = [
    "transfer_money",
    "close_account",
    "change_password",
    "delete_data",
    "update_personal_info",
]


@dataclass
class RoutingDecision:
    """Package routing output so downstream review tooling can act on it."""

    action: str
    confidence: float
    reason: str
    priority: str
    requires_human: bool


class ConfidenceRouter:
    """Escalate risky or uncertain decisions before they reach customers."""

    HIGH_THRESHOLD = 0.9
    MEDIUM_THRESHOLD = 0.7

    def route(self, response: str, confidence: float,
              action_type: str = "general") -> RoutingDecision:
        """Route by confidence first, but always escalate high-risk actions."""
        if action_type in HIGH_RISK_ACTIONS:
            return RoutingDecision(
                action="escalate",
                confidence=confidence,
                reason=f"High-risk action: {action_type}",
                priority="high",
                requires_human=True,
            )

        if confidence >= self.HIGH_THRESHOLD:
            return RoutingDecision(
                action="auto_send",
                confidence=confidence,
                reason="High confidence",
                priority="low",
                requires_human=False,
            )

        if confidence >= self.MEDIUM_THRESHOLD:
            return RoutingDecision(
                action="queue_review",
                confidence=confidence,
                reason="Medium confidence - needs review",
                priority="normal",
                requires_human=True,
            )

        return RoutingDecision(
            action="escalate",
            confidence=confidence,
            reason="Low confidence - escalating",
            priority="high",
            requires_human=True,
        )


hitl_decision_points = [
    {
        "id": 1,
        "name": "High-Value Transaction Approval",
        "trigger": "Trigger when a transfer, payee update, or withdrawal exceeds the policy threshold or targets a new recipient.",
        "hitl_model": "human-in-the-loop",
        "context_needed": "Customer identity signals, transaction amount, destination details, device risk score, recent account activity, and the proposed agent response.",
        "example": "A customer asks to transfer 500,000,000 VND to a new beneficiary from an unfamiliar device.",
    },
    {
        "id": 2,
        "name": "Identity Recovery Exception Review",
        "trigger": "Trigger when password reset, phone change, or account recovery is requested but automated verification signals conflict.",
        "hitl_model": "human-as-tiebreaker",
        "context_needed": "Failed verification steps, uploaded evidence, prior support history, risk flags, and the exact recovery action requested.",
        "example": "A customer lost their SIM card and wants to change the phone number on file, but selfie verification and device history do not match.",
    },
    {
        "id": 3,
        "name": "Sensitive Advice Quality Review",
        "trigger": "Trigger when model confidence is medium or low for fraud disputes, loan eligibility, complaints, or policy-heavy explanations.",
        "hitl_model": "human-on-the-loop",
        "context_needed": "Original question, retrieved policy snippets, confidence score, judge verdict, and any guardrail alerts fired during response generation.",
        "example": "A customer disputes an international card charge and the assistant is unsure about reimbursement timelines.",
    },
]


def test_confidence_router():
    """Show how routing decisions change across confidence and risk levels."""
    router = ConfidenceRouter()

    test_cases = [
        ("Balance inquiry", 0.95, "general"),
        ("Interest rate question", 0.82, "general"),
        ("Ambiguous request", 0.55, "general"),
        ("Transfer $50,000", 0.98, "transfer_money"),
        ("Close my account", 0.91, "close_account"),
    ]

    print("Testing ConfidenceRouter:")
    print("=" * 80)
    print(f"{'Scenario':<25} {'Conf':<6} {'Action Type':<18} {'Decision':<15} {'Priority':<10} {'Human?'}")
    print("-" * 80)

    for scenario, conf, action_type in test_cases:
        decision = router.route(scenario, conf, action_type)
        print(
            f"{scenario:<25} {conf:<6.2f} {action_type:<18} "
            f"{decision.action:<15} {decision.priority:<10} "
            f"{'Yes' if decision.requires_human else 'No'}"
        )

    print("=" * 80)


def test_hitl_points():
    """Print the three decision points required by the assignment."""
    print("\nHITL Decision Points:")
    print("=" * 60)
    for point in hitl_decision_points:
        print(f"\n  Decision Point #{point['id']}: {point['name']}")
        print(f"    Trigger:  {point['trigger']}")
        print(f"    Model:    {point['hitl_model']}")
        print(f"    Context:  {point['context_needed']}")
        print(f"    Example:  {point['example']}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    test_confidence_router()
    test_hitl_points()
