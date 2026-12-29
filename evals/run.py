"""Label accuracy on hand-written cases. Fails below the recorded floor."""
import sys

from app import Issue, Request, triage

CASES = [("App crashes on start", "bug"), ("Login fails with 500", "bug"), ("Upload is broken", "bug"),
         ("Screen freezes when saving", "bug"), ("Wrong total shown in cart", "bug"), ("Typo in README", "docs"),
         ("Docs miss the install step", "docs"), ("Explain config options in the guide", "docs"),
         ("Add dark mode", "feature"), ("Support CSV export", "feature"), ("Please allow custom themes", "feature"),
         ("Address field rejects apartment numbers", "bug")]
ok = sum(want in triage(Request(issue=Issue(title=t)))["labels"] for t, want in CASES)
print(f"label_accuracy={ok}/{len(CASES)}")
sys.exit(ok / len(CASES) < 0.5)
