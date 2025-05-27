# AGENTS.md

## Vision
Ship an MVP for Bar Shield that detects bar theft from CCTV and surfaces daily ROI.

## Coding standards
* Language ⇢ Python 3.11 (+ FastAPI) for backend; React + Vite for frontend.  
* Tests ⇢ pytest, 90% coverage gate.  
* Lint ⇢ ruff; Format ⇢ black.

## Rules for every PR
1. CI must pass.  
2. Include doc-strings & type hints.  
3. If touching ML code, add/refresh a notebook in `docs/`.

## Sensitive areas
* `ml/detection/` – heavy GPU jobs → keep batch scripts idempotent.  
* `ops/k8s/` – never hard-code secrets; use Helm values.  

_Anything not covered? Ask in the PR description._
