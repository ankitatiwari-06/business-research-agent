"""Offline test: the model, search and fetch are faked."""
import agent

PAGE = "Acme sells hand-made soap to hotels and boutique shops across Pune."
QUOTE = "hand-made soap to hotels and boutique shops"


def fake_llm(prompt):
    if prompt.startswith("Write up to 3"):
        return {"queries": ["acme"]}
    if prompt.startswith("Extract"):
        return {"claims": [
            {"section": "sells", "text": "Acme sells soap.", "quote": QUOTE},
            {"section": "sells", "text": "Acme has 50 shops.", "quote": QUOTE},
            {"section": "online", "text": "Acme is on Instagram.", "quote": "Follow Acme on Instagram today"},
        ]}
    if prompt.startswith("Does the QUOTE"):
        return {"supported": True}
    return {"ideas": [{"text": "idea A", "based_on": [1]}]}


def test_brief():
    agent.llm = fake_llm
    agent.search = lambda query: ["https://acme.test/"]
    agent.fetch = lambda url: PAGE
    body, flagged = agent.run("Acme").split("## Could not verify")
    assert "Acme sells soap. [1]" in body and "idea A (based on [1])" in body
    assert "50 shops" not in body and "50 shops" in flagged
    assert "on Instagram" not in body and "on Instagram" in flagged
    assert "Only 1 of 3 ideas" in body


if __name__ == "__main__":
    test_brief()
    print("PASS")
