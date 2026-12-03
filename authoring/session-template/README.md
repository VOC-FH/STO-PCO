# v2 session authoring template

This is the non-public scaffold for Sessions 2 and later. Bracketed prompts
mark material to replace. Use Session 1 for the course introduction and shared
procedures. The scaffold's PDF references use the published named destinations.
Use the [binding format](../../planning/session-format-v2.md) and
[Definition of Done](../../planning/session-dod.md) for the finished session.
Keep the student copy out of the authoring tree once it has its own home.

1. Copy the authoring files to `authoring/session-NN/`.
2. Copy the contents of `student/` to `STO/sessions/session-NN/`.
3. Rename `slides/session-NN.tex` with the zero-padded session number.
4. Set `SessionNumber`, `SessionTitle` and the date in `slides/session-metadata.tex`.
5. Replace the session key `sto-session-NN` with the matching zero-padded key.
6. Set the page budget, introduced interfaces and toolchain in `session.json`.
7. Replace the sample topic key `first` consistently across theory, exercise and assignment.
8. Add an exercise input for each additional topic.
9. Rename the starter consistently in the firmware and student trees.
10. Rename `assignment-N.y/` for each corresponding topic.
11. Add new dependencies, session-specific setup, figures, expected observations and release links.
12. Generate line references from unique source statements, following the [reference generator](../session-01/source-references.py).
13. Add the project-specific behavioural tests.
14. Generate the IDE starters and ZIP with `python3 authoring/session-NN/package-code.py`.
15. Wire the publication target in the [Makefile](../../Makefile).
16. Build the deck.
17. Stage the publication files explicitly.
18. Run `make check-session N=NN`.

For a plot route, add the script and example to the student resources and
set `zip_plot` in the session metadata. Follow the
[reference metadata](../session-01/session.json) for the keys.

For every interface named in session.json, replace or copy the profile in
slides/theory.tex. Keep the same capability rows across the session. Use the
unnumbered Summary at the end of Topics in Theory for comparisons that teach
across topics. Link comparison headings to their profiles and hand over from
the summary to the exercises. Use Wrap-up for lookup-only material.
