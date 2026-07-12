# Arm B: chaotic classical system

- **Purpose:** distinguish deterministic evolution from complete knowledge, finite precision, and practical prediction.
- **Model class:** chaotic classical dynamics deterministic under a specified model.
- **Known or assumed status:** the model is deterministic; any real apparatus would require model adequacy testing. No apparatus exists in this repository.
- **Inputs:** initial-state estimates, prior outputs, timing, and possible voltage, temperature, vibration, and environmental diagnostics.
- **Outputs:** binary observations, committed predictions, uncertainty and scoring records.
- **Controls:** simulated known-equation system, precision tiers, sensor ablations, chronological holdout, and leakage checks.
- **Expected observations:** prediction may improve with causally relevant measurements while long-horizon error grows under finite precision.
- **Possible confounders:** unmeasured state, noise, model misspecification, synchronization, threshold bias, leakage, and sensor disturbance.
- **Positive result meaning:** added state information improves prediction within the tested classical model.
- **Negative result meaning:** tested predictors or measurements were insufficient; it does not establish indeterminism.
- **Cannot establish:** metaphysical determinism of a physical apparatus or equivalence between simulation and ontology.
- **Requirements:** simulation software initially; a future physical oscillator would require reviewed hardware, calibration, expertise, and safety planning.
- **Status:** conceptual design; neither simulation nor physical trial has occurred.
- **Related hypotheses/assumptions:** formal records await Phase 1 review.
- **Next steps:** select a transparent simulation model, define binarization and horizons, expose seeds/precision, and preregister metrics.
