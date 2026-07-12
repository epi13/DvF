# Arm A: seeded pseudorandom generator

- **Purpose:** deterministic control showing that statistical appearance and observer-relative unpredictability do not establish indeterminism.
- **Model class:** algorithmically deterministic pseudorandom generation.
- **Known or assumed status:** deterministic given algorithm, state, and seed; no implementation or run is yet registered.
- **Inputs:** selected algorithm and version, concealed seed/state, predictor-visible history, later disclosure schedule.
- **Outputs:** binary sequence, committed predictions, scores, and exact reproduction after disclosure.
- **Controls:** no-seed and disclosed-seed phases; optionally a separately concealed generator.
- **Expected observations:** practical unpredictability before disclosure and exact reproducibility afterward, subject to correct implementation.
- **Possible confounders:** seed leakage, implementation differences, state resets, timing leakage, and adaptive evaluation.
- **Positive result meaning:** recovery or disclosure permits out-of-sample prediction/reproduction under a deterministic model.
- **Negative result meaning:** investigate implementation and information access; failure to recover a secret rule is not evidence of indeterminism.
- **Cannot establish:** the ontology of physical or quantum outcomes, or that all unpredictable sequences are deterministic.
- **Requirements:** specified PRNG software, versioned configuration, commitment mechanism, and scoring code; no laboratory equipment.
- **Status:** conceptual design; simulation and analysis are not implemented.
- **Related hypotheses/assumptions:** formal records are deliberately deferred until reviewed Phase 1 indexing.
- **Next steps:** review algorithm choice, threat model, disclosure protocol, metrics, hypothesis IDs, assumption IDs, and preregistration.
