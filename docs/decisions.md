# Design decisions: triagebot

## 1. First version
- Chosen: keyword rules
- Rejected: model first: nothing to compare against
- Cost: misses wording outside the rules
- Revisit when: a model beats 7/12 on a held-out set

## 2. Duplicates
- Chosen: word overlap at 0.5
- Rejected: embeddings: need a model
- Cost: misses reworded duplicates
- Revisit when: labeled duplicate pairs exist

## 3. GitHub access
- Chosen: MCP tools over an in-memory fake
- Rejected: live API first: unsafe to develop against
- Cost: integration is unproven
- Revisit when: a sandbox repo and least-privilege token exist

## 4. Safety
- Chosen: label allow-list, no code execution
- Rejected: free-form actions: injection could steer them
- Cost: cannot fix code
- Revisit when: a no-network sandbox is tested
