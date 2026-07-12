# Arm C: physical noise

- **Purpose:** test prediction and bias in ordinary physical noise without assuming that a physical source is fundamentally random.
- **Model class:** classical thermal or electronic noise with potentially accessible and inaccessible deterministic influences.
- **Known or assumed status:** physical but not device-independently certified; no source or dataset is currently available.
- **Inputs:** timestamped signal, environmental and device diagnostics, calibration, and permitted history.
- **Outputs:** binary sequence, health metrics, committed predictions, and scores.
- **Controls:** injected deterministic signals, simulated noise, sensor ablations, shielding/configuration comparisons, and leakage tests.
- **Expected observations:** biases, drift, or correlations may be predictable; whitening may change statistics but not establish ontology.
- **Possible confounders:** electromagnetic interference, digitizer artifacts, threshold drift, temperature, shared clocks, preprocessing leakage, and selection effects.
- **Positive result meaning:** a reproducible predictor identifies accessible structure in the tested device.
- **Negative result meaning:** no tested accessible predictor succeeded under the protocol; stronger conclusions require additional assumptions.
- **Cannot establish:** fundamental indeterminism, absence of hidden variables, or device-independent randomness.
- **Requirements:** initially simulation or suitably licensed imported data; future original work needs characterized electronics, calibration, expertise, and safety review.
- **Status:** conceptual design; no physical experiment or external-data analysis has occurred.
- **Related hypotheses/assumptions:** formal records await Phase 1 review.
- **Next steps:** choose simulation/import/original path, document data rights, define diagnostics and baselines, and preregister analysis.
