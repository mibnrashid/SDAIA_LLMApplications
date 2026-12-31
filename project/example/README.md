# The desk agent of Olive House

**Team:** Huda Al-Omari, Sami Darwish, Lina Haddad

**SDAIA Academy:** https://github.com/SDAIAAcademy

An agent for the tenants of an apartment building. It answers questions about the house rules, and it tells tenants when their repair will be done.

It has two tools: `search_documents` searches the house handbook by meaning, and `repair_status` looks up the repairs of one flat. The final answer is JSON with `answer`, `sources` and `needs_person`.

**In this repo:** `project.ipynb` (the agent and five test prompts with their outputs) and `documents/handbook.txt` (the house handbook).

**How to run it:** open `project.ipynb` in Google Colab, add your own key in Colab Secrets with the name `GEMINI_API_KEY`, and run the cells from top to bottom.

This is an example project for a course. The building, the handbook, the repairs, the messages and the team are invented. The answers come from a real run.
