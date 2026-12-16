# 運転モービルシミュレータ — 航空・車両（MT／AT）とAIモービル研究構想

**Project:** QAN Geometry Editor / Beyond VR  
**Status:** Research concept and staged software prototype  
**Version:** 0.1.0

## 1. Purpose

Develop a browser-based simulator for learning and experimenting with vehicle operation in a controlled virtual environment. The scope includes:

- **Aircraft:** basic cockpit orientation, control-surface concepts, taxi/take-off/flight/landing scenarios in a simplified simulation.
- **Cars — manual transmission (MT):** clutch, gear selection, accelerator, brake, engine speed and stalling concepts.
- **Cars — automatic transmission (AT):** selector positions, accelerator/brake, speed and simplified gear-shift behavior.
- **AI Mobile:** a virtual intelligent mobile agent that can act as a scenario instructor, explain vehicle state, generate safe practice situations, and provide feedback from simulated telemetry.

The simulator is an educational software prototype. It is not an approved flight-training device, driving-school curriculum, vehicle control system, or substitute for certified instruction.

## 2. Core simulator architecture

1. **QAN PI geometry layer:** generate roads, intersections, runways, taxiways, terrain, landmarks and modular vehicle meshes.
2. **Vehicle dynamics layer:** separate aircraft, MT car and AT car models. Keep parameters explicit and units documented.
3. **Input layer:** keyboard/gamepad controls with remapping, sensitivity settings, and an accessible simplified mode.
4. **Scenario engine:** closed-course practice, parking, gear selection, runway orientation, navigation and weather/visibility scenarios.
5. **AI Mobile layer:** explain simulated state, offer hints, select the next practice scenario and summarize performance. The AI must not claim that a simulated score certifies real-world competence.
6. **Telemetry and review:** record only synthetic simulator events by default; show a replay timeline and understandable explanations.
7. **Accessibility:** pause, restart, reduced motion, seated/keyboard-only mode, adjustable text and audio captions.

## 3. Vehicle-specific controls

### Aircraft (simplified)

- Pitch, roll and yaw concepts; throttle; landing gear state; flaps as an optional advanced concept.
- Instrument panel with airspeed, altitude, heading and vertical speed.
- Practice stages: familiarization, straight-and-level control, gentle turns, navigation markers and landing alignment.
- Wind and weather are optional scenario variables, clearly marked as simulated.

No real aircraft performance, emergency procedure, or flight instruction should be inferred from this simplified model.

### Manual car (MT)

- Clutch pedal, gear selector (including neutral and reverse), accelerator and brake.
- Simplified engine RPM, gear ratio, speed and stall logic.
- Practice: cockpit familiarization, starting, moving off, shifting up/down, stopping and closed-course maneuvering.
- Show why a simulated stall occurred; allow reset without penalty.

### Automatic car (AT)

- Selector states P/R/N/D and optional low-range modes, depending on the model.
- Accelerator, brake, speed and simplified automatic gear behavior.
- Practice: selector familiarization, smooth acceleration/deceleration, stopping and closed-course maneuvering.

The MT and AT models must remain distinct; do not silently apply manual clutch/gear behavior to the automatic model.

## 4. AI Mobile behavior

AI Mobile is a simulated co-pilot/instructor, not an autonomous real-world driver or pilot.

Allowed prototype functions:
- Describe current simulator state from explicitly available synthetic telemetry.
- Explain control concepts and why a simulated event occurred.
- Generate bounded practice scenarios with difficulty selected by the learner.
- Provide a post-session summary of simulator actions and optional hints.
- Detect invalid or missing simulator telemetry and ask for a reset.

Prohibited functions:
- Connecting to or controlling a real aircraft, car, steering system, throttle, brake, flight control, or public-road infrastructure.
- Presenting generated guidance as certified flight or driving instruction.
- Encouraging dangerous real-world maneuvers or bypassing safety systems.
- Claiming that simulator completion grants a license, qualification or proof of real-world ability.
- Inferring health, attention, impairment or psychological state from telemetry.

## 5. First implementation milestones

**M0 — Interface and scene:** a static WebGL cockpit/vehicle selection screen, QAN PI road/runway geometry and clear MT/AT/Aircraft modes.

**M1 — Ground vehicle sandbox:** low-speed closed-course car model; MT and AT controls; speed, RPM, gear and pedal indicators; pause/reset.

**M2 — Aircraft sandbox:** simplified 3D aircraft, basic attitude controls and instrument panel in a fictional training environment.

**M3 — AI Mobile instructor:** rule-based explanations and scenario prompts from synthetic telemetry. Add a language model only behind a transparent, user-controlled explanation interface.

**M4 — Evaluation:** deterministic tests for input mapping, gear states, pause/reset, units, scenario boundaries and telemetry replay. Publish limitations and known defects.

## 6. Safety, privacy and validation

- Start with keyboard/gamepad inputs and fictional closed environments. No hardware vehicle interfaces.
- Do not connect to real vehicles, aircraft, simulators with external control capability, or public infrastructure in the initial project.
- Keep physics explicitly simplified and label all values as simulated.
- Include pause, immediate reset, speed limits within scenarios and a no-motion mode.
- Use synthetic data; do not collect identity, location history, camera, microphone, biometric, health or neural data by default.
- Any future human-participant study requires informed consent, appropriate ethics review and competent supervision.
- A future professional-grade training system would need domain-expert review, validated physics, hazard analysis and applicable certification; this prototype makes no such claim.

## 7. Initial acceptance criteria

- User can choose Aircraft, Car MT or Car AT.
- The control panel changes to the correct vehicle-specific controls.
- MT clutch/gear logic and AT selector logic are separate and testable.
- Aircraft controls update a visibly simplified attitude/flight display.
- AI Mobile explanations use only current synthetic simulator state and are labeled as assistance.
- Pause and reset work in every mode.
- The page clearly states that it is a prototype and not certified training.

## 8. Prompt for an implementation AI (Grok Web Builder)

> Build a responsive browser-based WebGL prototype titled “運転モービルシミュレータ — 航空・車両（MT／AT）”. Add three selectable modes: Aircraft, Car Manual (MT), and Car Automatic (AT). Use a fictional closed training environment and simplified, clearly labeled physics. For MT, implement separate clutch, gear, accelerator and brake inputs with a simple RPM/stall model. For AT, implement P/R/N/D selector states, accelerator and brake, without a clutch pedal. For Aircraft, implement simplified pitch/roll/yaw and throttle with a small instrument panel. Add an AI Mobile instructor panel that explains only the current synthetic simulator state and offers optional practice prompts; it must not control real vehicles or claim certified instruction. Include pause, reset, keyboard/gamepad remapping, reduced-motion mode, accessible labels, telemetry replay and a visible safety/limitations notice. Do not use camera, microphone, location, accounts, external hardware interfaces or personal data. Keep the code modular so each vehicle model can be replaced later. Add deterministic tests for MT/AT control separation, aircraft control mapping, pause/reset and telemetry boundaries.

## 9. Research questions

- What level of simplified vehicle dynamics is useful for beginner learning without misleading users?
- How should the same training concept be represented across aircraft, MT and AT without conflating their controls?
- Can AI explanations improve understanding while remaining transparent, bounded and non-authoritative?
- What tests and expert review would be required before any use beyond a software demonstration?
