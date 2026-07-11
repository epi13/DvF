# DvF
A space to explore an assumption-indexed method for testing how far predetermined-outcome explanations can be pushed before they cease to match observation.


# Constraint Without Predetermination

##

## An Operational Investigation of Determinism, Randomness, and Multiple Possible Outcomes

### Abstract

Discussions of determinism commonly assume a binary opposition: an event is either determined or random. This dissertation challenges that opposition by distinguishing several concepts ordinarily compressed into the word *determinism*: lawfulness, causal constraint, uniqueness of outcome, predictability, computability, locality, and global predetermination. A process may be lawful without selecting a unique result, deterministic yet unpredictable, probabilistic without being arbitrary, or globally deterministic while appearing indeterminate to embedded observers.

The central thesis is that physical law may determine the **range and structure of admissible outcomes** without determining one unique realized outcome in advance. This position, described here as **constrained openness**, differs both from classical determinism and from unstructured randomness. Quantum mechanics supplies the clearest domain in which to investigate this possibility, but its probabilistic predictions do not by themselves establish metaphysical indeterminism.

Because the entire physical state of the universe cannot be duplicated and rerun, the proposition that “the identical complete state can produce multiple futures” cannot be tested directly. The dissertation therefore develops a hierarchy of operational tests. These tests ask whether information physically available before a measurement can predict its outcome beyond quantum limits, and whether observed correlations can be reproduced by local, noncontextual, measurement-independent deterministic models.

A comparative experiment is proposed in which the same prediction system analyzes deterministic pseudorandom generators, chaotic classical systems, ordinary physical noise, single-photon measurements, and entangled-photon Bell trials. A deterministic computer serves as the verifier rather than the source of randomness. Bell violations, predictive-performance tests, causal separation, contextuality tests, and conditional min-entropy estimates jointly distinguish ordinary ignorance from stronger forms of operational indeterminacy.

The experiment cannot exclude every conceivable deterministic metaphysics. In particular, unrestricted superdeterminism and nonlocal hidden-variable theories remain logically possible. It can, however, progressively eliminate testable classes of deterministic explanation and state exactly which assumptions are required for each conclusion.

---

# 1. The central problem

The traditional formulation is:

> Either an event is determined, or it is random.

This formulation is inadequate because the two terms do not describe a single shared dimension.

“Determined” may mean any of the following:

1. The event obeys physical laws.
2. The event has causes.
3. The complete present state uniquely fixes the future.
4. The outcome was fixed by the initial state of the universe.
5. The outcome is predictable in principle.
6. The outcome is computable.
7. The outcome possesses a value before measurement.

These are not equivalent.

Likewise, “random” may refer to:

1. Lack of knowledge.
2. Practical unpredictability.
3. Sensitivity to initial conditions.
4. Membership in a probability distribution.
5. Algorithmic incompressibility.
6. Absence of a prior determining fact.
7. Absence of meaningful causal structure.

A quantum probability distribution is highly structured. It is therefore misleading to call quantum events “random” without specifying whether randomness means unpredictability, irreducibility, absence of hidden variables, or absence of all causation.

The dissertation begins from the proposition that **lawful constraint and unique outcome selection are separate functions**. A law may specify what can happen, with what probabilities and correlations, without selecting one outcome as the only physically possible continuation.

---

# 2. Central thesis

The principal thesis is:

> Physical determinacy should be divided into constraint and selection. Existing experiments strongly support the claim that quantum laws determine structured constraints on outcomes, while no locally causal, noncontextual, measurement-independent assignment of predetermined values reproduces all observed quantum correlations. This supports operational openness but does not, without additional assumptions, prove absolute metaphysical indeterminism.

The term **constrained openness** describes a process in which:

* the possible results are restricted;
* their probabilities are governed by stable laws;
* correlations between results are precisely specified;
* not every conceivable result is allowed;
* but the physical description does not select one unique individual result in advance.

This is neither chaos nor arbitrary randomness. It is also weaker than the assertion that reality is fundamentally indeterministic.

---

# 3. A formal distinction between constraint and selection

Let (s_t) represent the complete state of a system at time (t), relative to a stated physical model. Let

[
T(s_t)
]

be the set of states permitted immediately afterward.

Under strict deterministic uniqueness,

[
|T(s_t)|=1.
]

Under constrained openness,

[
1<|T(s_t)|<|\mathcal{S}|,
]

where (\mathcal{S}) is the total state space.

The second condition means the law excludes many outcomes but permits more than one.

A probability rule may then assign:

[
P(s_{t+1}\mid s_t).
]

The existence of this probability distribution does not resolve whether the alternatives are:

* genuinely open;
* secretly selected by an unobserved variable (\lambda);
* all realized in separate branches;
* selected through a stochastic collapse;
* or globally fixed through boundary conditions inaccessible to the observer.

The mathematics describes the distribution. The ontology requires further argument.

This distinction also separates **determinism** from **predetermination**. A local transition rule might be deterministic without implying that the entire history was meaningfully encoded in an initial cosmic instant. Conversely, a globally fixed history might exist even where local laws are expressed probabilistically.

---

# 4. The methodological approach

The method developed in this dissertation may be called the **constraint-first method**.

It reflects a general way of approaching conceptual problems:

### First: identify the hidden binary

The investigation begins by asking whether the two options presented are actually logical opposites. Determinism and randomness are not exact opposites. The direct negation of deterministic uniqueness is merely the denial that one complete state and law select exactly one future.

### Second: separate the bundled concepts

The analysis separates lawfulness, causation, uniqueness, predictability, computability, locality, contextuality, and predetermination.

This prevents evidence against one form of determinism from being treated as evidence against every possible form.

### Third: distinguish the model from reality

A model may be deterministic, probabilistic, or stochastic without proving that reality itself possesses the same metaphysical character. Predictive success is evidence for a model’s structure, not automatic proof that its mathematical objects exhaust reality.

### Fourth: replace absolute questions with nested hypotheses

Rather than asking only, “Is reality deterministic?”, the method asks increasingly demanding questions:

1. Can a known deterministic model explain the results?
2. Can hidden classical variables improve prediction?
3. Can a local deterministic model reproduce the correlations?
4. Can a noncontextual predetermined-value model reproduce them?
5. Could a nonlocal deterministic model reproduce them?
6. Could the settings and outcomes share a common predetermined cause?

Each experiment eliminates or weakens a particular class of explanation.

### Fifth: include imitations and controls

A system that merely appears unpredictable must be compared with known deterministic systems that also appear unpredictable. Otherwise, unpredictability may be mistaken for indeterminism.

### Sixth: state what the experiment cannot establish

The strongest conclusion should never exceed the assumptions that generate it.

---

# 5. Why a deterministic computer can participate in the test

A deterministic computer cannot produce new physical entropy from a completely known fixed state through an ordinary algorithm. Given identical program state, input, and hardware evolution, it produces the same output.

That does not prevent it from testing probabilistic physical claims.

A balance scale does not need to possess the mass it measures. Similarly, a computer does not need to be indeterministic to:

* record physical outcomes;
* calculate correlations;
* compare models;
* test statistical inequalities;
* verify predictions submitted in advance;
* estimate conditional entropy;
* or identify information leakage.

The computer is the **verifier**, not necessarily the origin of the outcome.

A computer can also represent several possible futures simultaneously. For example, it can calculate a probability tree without randomly realizing any branch. Its own determinism therefore does not imply that the modeled system is deterministic.

The crucial distinction is between:

[
\text{deterministic processing of evidence}
]

and

[
\text{deterministic production of the physical evidence}.
]

A deterministic algorithm may also extract nearly uniform bits from a physical source that already contains certified entropy. The extraction algorithm concentrates or regularizes that entropy; it does not create it from nothing.

---

# 6. What can actually be tested?

The strongest metaphysical proposition would be:

> Exactly the same complete physical state can produce different subsequent states.

That statement cannot be tested directly. Reproducing the complete state would require resetting the experimental apparatus, laboratory, environment, observers, and the relevant universe to precisely the same condition.

Ordinary experimental repetition only establishes that several preparations are operationally equivalent according to the variables we can measure.

The experimentally accessible question must therefore be reformulated:

> Does any information physically available before the outcome allow an observer to predict that outcome better than the applicable probabilistic theory permits?

This is a question about **predictive accessibility** rather than absolute ontology.

A second accessible question is:

> Can the observed results be explained by a specified class of predetermined-value models?

Bell’s theorem showed that quantum predictions are incompatible with local hidden-variable models satisfying Bell’s assumptions. The later CHSH formulation translated this conflict into an experimentally usable inequality.

Modern loophole-free experiments have observed violations while addressing the major locality and detection loopholes. These experiments reject local-realist model classes under their stated independence and statistical assumptions; they do not rule out every logically imaginable deterministic universe.

Kochen and Specker separately demonstrated the impossibility of consistently assigning noncontextual predetermined values to all relevant quantum observables while preserving the required functional relationships. This constrains deterministic models in which a measurement merely reveals a value that exists independently of the measurement context.

---

# 7. The proposed experiment

## The Constraint–Selection Test

The proposed research program compares several systems using the same data-recording, prediction, and statistical infrastructure.

The purpose is not merely to ask whether each output sequence looks statistically random. Many deterministic systems pass ordinary randomness tests. The purpose is to determine **what kind of explanation remains available for each system**.

## 7.1 Experimental arms

| Arm | Source                                   | Known status                                    | Purpose                                                                                 |
| --- | ---------------------------------------- | ----------------------------------------------- | --------------------------------------------------------------------------------------- |
| A   | Seeded pseudorandom generator            | Algorithmically deterministic                   | Shows that statistical randomness does not prove indeterminism                          |
| B   | Chaotic classical apparatus              | Deterministic under its model                   | Shows that sensitivity and incomplete measurement create practical unpredictability     |
| C   | Thermal or electronic noise              | Physical but not device-independently certified | Shows the limits of treating physical noise as automatically fundamental                |
| D   | Single-photon beam-splitter measurements | Quantum probabilistic prediction                | Tests repeatable state preparation and individual-outcome predictability                |
| E   | Entangled-particle Bell experiment       | Quantum nonlocal correlations                   | Tests local predetermined-value explanations and certifies conditional unpredictability |

All arms produce binary outputs so that the same predictors and scoring rules may be used.

---

# 8. Phase I: deterministic controls

## 8.1 Pseudorandom control

A cryptographic or ordinary pseudorandom generator produces a bit sequence from a concealed seed.

During the first portion of the experiment, the prediction system does not receive the seed. The outputs may be practically unpredictable and may pass standard statistical tests.

Later, the seed and algorithm are disclosed. Every past output can then be reproduced exactly.

This demonstrates:

> Unpredictability relative to an observer does not establish that an outcome lacked a prior determining state.

A second pseudorandom generator may remain secret throughout the trial. Its continued unpredictability must not be mistaken for physical indeterminism merely because the investigators fail to recover its rule.

## 8.2 Chaotic control

A chaotic physical system, such as an electronic chaotic oscillator, records both output bits and increasingly precise environmental and internal measurements.

Predictors receive voltage, temperature, timing, vibration, and prior-state data. Prediction should improve as more causally relevant variables become available, although exact prediction may remain practically impossible because of measurement limitations.

This arm establishes the difference between:

* deterministic evolution;
* complete knowledge;
* finite precision;
* and practical prediction.

---

# 9. Phase II: single-photon outcome prediction

A heralded single-photon source sends photons to a nominally balanced beam splitter. Two detectors represent outcomes (0) and (1).

The state-preparation system records:

* emission timing;
* detector temperature;
* source power;
* beam-splitter temperature;
* polarization;
* phase;
* vibration;
* detector recovery time;
* prior detection history;
* and all available electronic diagnostics.

Before each registered outcome, an independent prediction system submits a probability:

[
q_i=P(Y_i=1\mid Z_i),
]

where (Z_i) contains all permitted pre-outcome information.

The prediction must be cryptographically committed before the detector event, preventing later revision.

The predictor is evaluated using log loss, calibration, Brier score, and out-of-sample accuracy. A chronological test set prevents the model from learning from future data.

The key comparison is not merely whether the predictor exceeds 50 percent. Real equipment may contain biases. Instead, the predictor must be compared against the best calibrated quantum and apparatus model.

A reproducible predictive advantage associated with a previously unrecognized physical variable would show that some of the apparent uncertainty was epistemic. It would not necessarily overthrow quantum mechanics; it might identify classical drift or imperfect preparation.

A stable advantage that remained after eliminating leakage, detector artifacts, timing effects, and preparation errors would constitute evidence against the claim that the standard quantum state is maximally predictive for the tested apparatus.

---

# 10. Phase III: Bell-based certification

The strongest phase uses separated entangled systems.

Each station receives one member of an entangled pair. Measurement settings (X) and (Y) are selected after pair preparation and sufficiently quickly that the relevant events are spacelike separated.

Each station produces an output (A) or (B).

The CHSH statistic is:

[
S=E(A_0B_0)+E(A_0B_1)+E(A_1B_0)-E(A_1B_1).
]

Local hidden-variable models satisfy:

[
|S|\leq 2.
]

Quantum theory permits larger values, up to (2\sqrt{2}) in the ideal case.

A statistically valid violation rejects the hypothesis that the correlations arose from local predetermined instructions independent of the measurement choices. Bell’s original result and CHSH do not eliminate nonlocal deterministic theories or theories that reject measurement independence.

## 10.1 Multiple setting sources

The experiment should be repeated using several methods of selecting measurement settings:

1. A seeded pseudorandom generator.
2. A local physical random source.
3. A remote independent random source.
4. Astronomical photon events.

Cosmic Bell experiments have used light from distant stars and quasars to choose measurement settings, pushing a possible shared cause between settings and laboratory outcomes far into the past. This narrows the plausible common-cause window but cannot logically eliminate a universe-wide superdeterministic correlation.

The comparison between setting sources is important. If a Bell violation appeared only when one particular setting generator was used, that would indicate an experimental dependency or potential causal correlation requiring investigation.

---

# 11. The adversarial predictor

A central original component is the inclusion of an adversarial prediction system.

The predictor receives every item of permitted past information but is denied:

* the future measurement setting;
* protected detector outputs;
* post-event timing data;
* and communication from the separated station during the trial.

Before each event, it commits to either:

* a binary prediction;
* or a probability distribution over the possible outcomes.

The experiment then asks:

> Can any physically instantiated predictor exploit past information to outperform the bound certified by the observed correlations?

The predictor may include:

* statistical models;
* recurrent neural networks;
* symbolic regression;
* causal discovery;
* hidden Markov models;
* spectral analysis;
* timing analysis;
* and explicitly proposed hidden-variable models.

A machine-learning failure alone means very little. The model may simply be inadequate. Its evidential value comes from combining predictive failure with physical no-go tests and carefully stated causal assumptions.

---

# 12. The operational measure of openness

Define conditional guessing probability as:

[
P_{\mathrm{guess}}(Y\mid X,E),
]

where:

* (Y) is the outcome;
* (X) is the measurement setting;
* (E) represents all side information available to a potential predictor.

Conditional min-entropy is then:

[
H_{\min}(Y\mid X,E)
===================

-\log_2 P_{\mathrm{guess}}(Y\mid X,E).
]

If the guessing probability equals one, the conditional min-entropy is zero: the outcome is fully predictable given the side information.

If the Bell-test results establish a positive lower bound on conditional min-entropy, then no adversary within the assumed physical model and causal constraints can predict every outcome.

Bell-based randomness certification has been experimentally demonstrated, and later work has generated more certified output entropy than the trusted randomness consumed in choosing settings.

This is properly described as **certified operational randomness**. It does not establish the metaphysical proposition that no deeper deterministic description exists under any assumptions whatsoever.

---

# 13. Hypotheses

## Hypothesis 1: Accessible deterministic completion

There exists a physically accessible variable or predictor (F) such that:

[
P(F(Z_i,X_i)=Y_i)
]

exceeds the best quantum prediction by a preregistered, statistically significant margin on held-out trials.

Evidence for this hypothesis would indicate that the quantum description or apparatus model omitted predictively relevant information.

## Hypothesis 2: Local predetermined outcomes

The Bell data can be generated by a local hidden-variable model satisfying measurement independence.

This hypothesis predicts compliance with the applicable Bell inequality. A robust violation rejects this model class.

## Hypothesis 3: Noncontextual predetermined values

Measurement outcomes reveal values that were assigned independently of which compatible measurements were performed alongside them.

A contextuality inequality violation rejects the relevant noncontextual model class. Kochen–Specker-type results identify why a universal context-independent assignment cannot reproduce the quantum structure.

## Hypothesis 4: Maximal operational quantum prediction

No extension using information compatible with the experiment’s causal-independence assumptions improves predictive power beyond quantum theory.

Colbeck and Renner derived a result of this type under an explicit free-choice or measurement-independence assumption. The assumption is essential and must not be concealed in the conclusion.

## Hypothesis 5: Unrestricted predetermination

Every setting, outcome, prediction, apparent experimental choice, and data record was globally fixed through prior conditions.

This hypothesis is not falsifiable if it is allowed to absorb every possible result. Its compatibility with all evidence is therefore not an experimental strength. It is a metaphysical possibility with little discriminatory predictive content unless developed into a model that makes distinct empirical predictions.

---

# 14. Possible results and their meanings

| Result                                                                | Supported conclusion                                                | Unsupported conclusion                        |
| --------------------------------------------------------------------- | ------------------------------------------------------------------- | --------------------------------------------- |
| PRNG appears random until seed disclosure                             | Ignorance can imitate randomness                                    | All randomness is deterministic               |
| Chaotic prediction improves with added measurements                   | Some unpredictability is epistemic                                  | Every hidden variable is measurable           |
| Photon outcomes correlate with apparatus variables                    | Experimental uncertainty was partly classical                       | Quantum theory is false                       |
| Predictor beats quantum bounds after replication and leakage controls | Standard predictive completeness is challenged                      | Reality is necessarily local or deterministic |
| Bell inequality is robustly violated                                  | Local measurement-independent predetermined-value models fail       | Every form of determinism is false            |
| Positive device-independent min-entropy is certified                  | Outcomes are unpredictable to adversaries within stated assumptions | No global deterministic ontology is possible  |
| No predictor succeeds                                                 | No tested predictor found exploitable structure                     | No possible predictor could ever exist        |

This table is essential because it prevents the dissertation from turning a conditional physical result into an absolute metaphysical declaration.

---

# 15. Falsifiability

The constrained-openness framework would be weakened if a reproducible variable were discovered that predicted individual quantum outcomes while preserving the other observed quantum statistics.

It would be especially challenged by a model that:

1. specifies the hidden variable before measurement;
2. makes novel individual-outcome predictions;
3. survives blinded replication;
4. closes timing and detector loopholes;
5. explains Bell-type correlations;
6. and does not merely place the measurement settings inside the same unfalsifiable predetermined narrative.

Conversely, continued Bell and contextuality violations, positive conditional min-entropy, and failure of preregistered predictors would progressively constrain deterministic completions.

The dissertation therefore does not use “falsifiable” to mean that one experiment can settle all metaphysics. It means each defined model class makes a prediction that can fail.

---

# 16. The role of PBR and related no-go results

The Pusey–Barrett–Rudolph theorem constrains models in which the quantum state represents only incomplete information about an underlying physical state, provided independently prepared systems possess independently distributed underlying states. Under that preparation-independence assumption, overlapping underlying-state distributions for distinct pure quantum states conflict with quantum predictions.

This does not prove that every epistemic interpretation is impossible. It demonstrates the recurring structure of quantum-foundational results:

> A powerful conclusion is obtained only after an explicit set of assumptions is stated.

Bell requires assumptions involving causal locality and measurement independence. Kochen–Specker targets noncontextual value assignments. PBR uses preparation independence. Colbeck–Renner relies on a form of free measurement choice.

The dissertation’s contribution is not another unsupported declaration that hidden variables are impossible. It is an **assumption-indexed map** of which deterministic positions survive which tests.

---

# 17. Anticipated philosophical conclusion

The expected conclusion is not that randomness has been established as a substance or force.

It is instead:

> Nature displays lawful structure without supplying empirical support for a locally accessible mechanism that selects each individual quantum result in advance.

This leaves several ontological possibilities open:

* fundamental stochastic selection;
* deterministic global branching;
* nonlocal hidden-variable dynamics;
* retrocausal boundary constraints;
* objective collapse;
* or a deeper framework not represented by existing interpretations.

The experimentally grounded statement is narrower:

> Under specified causal-independence, locality, and quantum-model assumptions, the observed result is not predictable from accessible prior information, and certain classes of predetermined-value explanations are incompatible with the data.

This may be called **operational indeterminacy** or **constraint without accessible selection**.

---

# 18. Proposed chapter structure

## Chapter 1 — The false binary

A conceptual history of determinism and randomness, establishing that they are not simple opposites.

## Chapter 2 — Determinism decomposed

Definitions of lawfulness, causal determination, state uniqueness, predictability, computability, locality, contextuality, and predetermination.

## Chapter 3 — Constraint without selection

Development of the formal transition-set model and the concept of constrained openness.

## Chapter 4 — The epistemic limit of repetition

Analysis of why the complete physical state cannot be duplicated and why experimental repetition does not literally rerun the same universe.

## Chapter 5 — Computers as deterministic verifiers

Explanation of pseudorandomness, simulation, entropy processing, prediction, and why deterministic computation can evaluate evidence for physical indeterminacy.

## Chapter 6 — Quantum no-go results

Bell, CHSH, Kochen–Specker, PBR, predictive-completeness results, and the assumptions associated with each.

## Chapter 7 — Experimental architecture

Detailed design of the deterministic controls, photon tests, Bell apparatus, setting generators, causal separation, preregistration, and predictor commitments.

## Chapter 8 — Statistical methodology

Prediction scoring, calibration, Bell-test statistics, memory-resistant analysis, conditional min-entropy, error control, and blinded replication.

## Chapter 9 — Results

Presentation of control-arm predictability, photon-arm prediction attempts, Bell values, entropy bounds, and comparison between setting sources.

## Chapter 10 — The surviving deterministic positions

Identification of which deterministic models were rejected, constrained, left untouched, or rendered empirically empty.

## Chapter 11 — From physical tests to metaphysical restraint

Argument that the best-supported view is neither blanket determinism nor an undefined appeal to randomness, but lawful constraint combined with unresolved outcome selection.

---

# 19. Original contribution

The dissertation would make four principal contributions.

First, it supplies a vocabulary that prevents causal law, predictability, and cosmic predetermination from being treated as identical.

Second, it develops constrained openness as a formal middle position between unique deterministic evolution and arbitrary disorder.

Third, it proposes an experimental architecture that subjects known deterministic systems and quantum systems to the same adversarial prediction procedure.

Fourth, it introduces an assumption ledger: every empirical conclusion is explicitly paired with the locality, independence, preparation, and model assumptions needed to obtain it.

The originality is not the claim that Bell tests or quantum randomness certification are new. The originality lies in using them within a comparative framework designed to answer a more careful philosophical question:

> Does physical law select the event, or does it determine only the structured space within which the event occurs?

---

# Conclusion

The inability to rerun an identical total state imposes a genuine epistemic limit. We cannot directly watch one complete state produce two different futures. We can, however, test whether increasingly broad classes of deterministic explanations can reproduce, predict, or causally account for observed results.

A deterministic computer does not invalidate this project. It formalizes predictions, enforces precommitment, analyzes evidence, and distinguishes statistical appearance from physically certified unpredictability.

The resulting position is deliberately restrained:

> Quantum experiments do not compel the conclusion that reality is randomness all the way down. They show that ordinary local predetermination, noncontextual pre-existing values, and accessible hidden prediction cannot all be retained while reproducing the observed phenomena under the relevant assumptions.

The question is therefore not simply whether reality is deterministic or random. The more productive question is:

> Which parts of an event are fixed by law, which are fixed by prior state, which are merely unpredictable to us, and which—if any—remain genuinely open until the event occurs?

That question is both philosophically richer and experimentally tractable.
