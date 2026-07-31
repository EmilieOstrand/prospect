# Optional original expert briefing material

For the fairest human-versus-LLM comparison, place text exports of the same hydrological background material supplied to the human experts in this folder. Notebook 01 reads `.md`, `.txt`, `.csv`, and `.json` files here and appends them to the base prompt.

The paper supplement describes the briefing package as including catchment overview information, land use, river and tributary profiles, time of concentration, subcatchment area and soil information, and precipitation statistics. Maps and figures should be converted to a faithful text/table description or supplied through an API input method that supports the original files.

Do **not** place seed realizations, human answers, expert scores, or published Decision Maker values here. Those would contaminate the elicitation.

Leaving this folder empty runs a **question-only baseline** with the minimal context in `data/study_context.md`; it is not an exact reproduction of the information condition used for the human panel.
