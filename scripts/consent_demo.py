"""Offline teaching model only. No SurfCore dependency, network or action execution."""
from dataclasses import dataclass
from itertools import product


@dataclass(frozen=True)
class Request:
    target: str
    text: str
    audience: str


def permit(request, supervisor, persona):
    # One bound request per permit. Changing the target or content invalidates it.
    if supervisor != "allow" or persona != "allow":
        return None
    return {request}


def consume(ticket, request):
    if not ticket or request not in ticket:
        return False
    ticket.remove(request)
    return True


def visible(notes, audience):
    # Filter before retrieval. This toy assumes the caller already verified identity.
    return [text for scope, text in notes if scope in {"public", audience}]


def demo():
    draft = Request("draft-7", "增加一句图注", "private-a")
    states = ("allow", "deny", "unknown")
    allowed = []
    for supervisor, persona in product(states, repeat=2):
        if permit(draft, supervisor, persona):
            allowed.append((supervisor, persona))
    assert allowed == [("allow", "allow")]
    ticket = permit(draft, "allow", "allow")
    assert not consume(ticket, Request("draft-8", draft.text, draft.audience))
    assert not consume(ticket, Request(draft.target, "更改标题", draft.audience))
    assert not consume(ticket, Request(draft.target, draft.text, "public"))
    assert consume(ticket, draft)
    assert not consume(ticket, draft)
    notes = [("public", "已发布海报"), ("private-a", "未公开草稿")]
    assert visible(notes, "public") == ["已发布海报"]
    assert visible(notes, "private-b") == ["已发布海报"]
    assert len(visible(notes, "private-a")) == 2
    print("9 combinations, 1 allowed. Scope, request binding and replay checks passed.")


if __name__ == "__main__":
    demo()
