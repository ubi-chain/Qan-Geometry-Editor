# Beyond VR — Physical Movement Rehabilitation Design

**Status:** research and software-design proposal; not a medical device or treatment protocol.  
**Goal:** make Beyond VR adaptable to clinician-approved physical movement practice, while keeping the participant safe and in control.

## Intended use

A future Beyond VR module may provide a virtual environment in which a person practises movements that have already been assessed and approved by a qualified rehabilitation professional. Possible use cases include guided range-of-motion practice, balance or coordination exercises, functional task rehearsal, and motivation through gentle interactive environments. Which exercises are appropriate depends on the individual, diagnosis, current ability, and professional assessment.

The software must not prescribe exercises, set treatment intensity, diagnose impairment, or replace a physiotherapist, occupational therapist, physician, or in-person assessment.

## Interaction architecture

1. **Professional-defined plan:** a qualified professional selects the movement, allowed range, repetitions, rest intervals, support requirements, and stop conditions. The application does not invent a treatment plan.
2. **Participant setup:** explain the activity, confirm readiness, allow seated or supported modes where appropriate, and provide a clear cancel/stop control.
3. **Movement input:** start with manually entered or simulated joint-angle data. Later prototypes may optionally use a camera or wearable sensor, with explicit opt-in and local processing where feasible.
4. **Visual feedback:** show a simple avatar or target path, slow demonstrations, and non-judgmental feedback. Avoid scores that pressure a participant to exceed their prescribed range.
5. **Session summary:** record only necessary session data such as exercise identifier, completed/paused/stopped status, user-reported comfort, and optional measured range if a validated sensor is used.
6. **Professional review:** export a participant-approved summary for review. Do not automatically alter the plan based on a machine-learning prediction.

## Safety requirements

- A visible, immediate stop/pause control must be available throughout every activity.
- Never encourage a person to push through pain, dizziness, shortness of breath, chest discomfort, unusual weakness, numbness, or loss of balance. Stop the session and follow the person's care team's instructions; urgent or severe symptoms require appropriate medical help.
- No unsupervised standing or balance challenge for a person whose care team has not cleared it.
- Provide seated, low-motion, and no-motion observation modes; do not assume a participant can stand, walk, lift, or use both limbs.
- Respect clinician-set movement limits and rest periods; never automatically increase intensity or range.
- Support accessibility: large controls, captions, audio cues that can be muted, adjustable speed, contrast options, one-step instructions, and caregiver/professional assistance.
- Prevent headset use from obscuring real-world hazards. Clear the physical play area and use a safe seated setup when uncertain.
- The application is not an emergency monitor and cannot guarantee fall prevention.

## Deep learning: appropriate and inappropriate roles

**Initial phase:** use synthetic motion trajectories to test coordinate transforms, smoothing, missing-sample handling, range visualization, and session-summary generation. Compare algorithms against known synthetic ground truth.

**Later research phase:** any real movement dataset requires informed consent, data minimization, secure storage, clear purpose limitation, and independent ethics review where applicable. A qualified professional must define meaningful outcomes and review results.

Potential future ML tasks, only after validation:
- detecting missing or obviously corrupted sensor samples;
- estimating a joint angle from a supported, validated sensor configuration;
- summarizing movement consistency against a professional-defined target.

Do not use a model to diagnose a condition, infer pain or emotional state, decide whether someone is safe to stand, autonomously prescribe exercises, or change rehabilitation intensity. Keep deterministic safety limits outside the ML model. Always provide a non-ML path.

## Data protection

- Default to no video/audio recording and no cloud upload.
- If camera input is later enabled, show a clear indicator and obtain explicit opt-in; process locally where feasible and discard raw frames by default.
- Store only the minimum required movement/session data. Separate identity from session records and encrypt data in transit and at rest if synchronization is introduced.
- Never commit identifiable health, movement, video, biometric, neural, or genetic data to this public repository.
- Provide access, export, correction, and deletion workflows appropriate to the eventual deployment.

## Phased implementation

### Phase 0 — safe interaction mock-up
- [ ] Build a no-camera, keyboard/controller-driven exercise scene.
- [ ] Add pause/stop, seated mode, adjustable speed, rest prompts, and session-state summary.
- [ ] Use synthetic joint trajectories only.
- [ ] Validate coordinate conventions and boundary checks with automated tests.

### Phase 1 — sensor sandbox
- [ ] Define a versioned motion-data schema with units, coordinate frame, timestamp, and missing-value policy.
- [ ] Add prerecorded synthetic trajectories and sensor dropout simulations.
- [ ] Add visual overlays for target range vs. observed range without treatment advice.

### Phase 2 — professional-supervised feasibility
- [ ] Obtain clinical/rehabilitation collaborators and independent ethics review before participant research.
- [ ] Define a narrow population, movement, inclusion/exclusion criteria, safety protocol, and outcome measures with professionals.
- [ ] Validate hardware and software accuracy against an appropriate reference.
- [ ] Run supervised usability/safety evaluation before any clinical-effectiveness claims.

### Phase 3 — validated deployment assessment
- [ ] Complete risk management, privacy/security assessment, accessibility testing, and applicable regulatory review.
- [ ] Make no medical-device or treatment claims until the relevant evidence and regulatory requirements are met.

## Acceptance criteria for the first prototype

- The participant can stop immediately from any screen.
- No movement is required to explore the environment.
- A plan cannot exceed configured movement bounds.
- The app never automatically raises repetitions, speed, range, or difficulty.
- Missing or invalid sensor values produce an explicit “data unavailable” state, not a guessed movement.
- The user can complete a session without camera, microphone, network connection, or ML.
- All example data is synthetic and clearly labelled.

## Prompt for Grok Web Builder / coding agents

> Extend QAN Geometry Editor with a Beyond VR physical-movement practice **prototype**, following `docs/beyond-vr-rehabilitation.md`. Build a browser-based, accessible, no-camera demo first: seated mode, avatar target path, slow step-by-step instruction, adjustable display speed, rest state, and a large always-visible pause/stop control. Use synthetic joint trajectories and a professional-configured movement envelope; never prescribe exercises or infer safe limits. Do not add automatic intensity progression. Show missing sensor data as unavailable. Keep all data local and synthetic. Include unit tests for coordinate transforms, bounds enforcement, stop-state behavior, and missing samples. Label the experience as a research prototype, not a medical device or substitute for rehabilitation professionals. Do not collect identifiable health, video, biometric, neural, or genetic data.
