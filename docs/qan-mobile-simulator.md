# 航空、車　マニュアルオートマ含め運転モービルシミュレータ

**Project:** QAN Mobile Simulator / AI Mobile  
**Status:** early-stage research and simulation prototype  
**Scope:** virtual simulation only; not a certified flight trainer, driving school simulator, autonomous-vehicle controller, or safety-critical system.

## 1. Purpose

Build a unified simulation environment for:
- aircraft operation and flight procedures;
- road vehicles with manual transmission (MT) and automatic transmission (AT);
- AI-controlled mobile agents that navigate virtual roads, air corridors, depots, and test courses.

The goal is to study control interfaces, vehicle dynamics, route planning, decision-making, human–AI interaction, and safe testing before considering any physical hardware.

## 2. Simulation modules

### A. Road vehicle — MT
Model a simplified manual gearbox with clutch, gear selection, throttle, brake, steering, engine speed, and vehicle speed. The simulation should teach the relationship between controls without presenting itself as a real-world driving qualification. Include a low-speed practice course, clear instrument display, reset, pause, and emergency stop.

### B. Road vehicle — AT
Model accelerator, brake, steering, selector states (P/R/N/D), speed, and simplified braking/traction behavior. Provide the same course and comparable telemetry as MT so the two control styles can be evaluated consistently.

### C. Aircraft
Begin with a simplified fixed-wing aircraft model in a virtual environment: pitch, roll, yaw, throttle, airspeed, altitude, heading, climb/descent, and waypoint navigation. Add a helicopter or other aircraft only as a later, separate model. Use fictional training scenarios and clearly label all physics as simplified.

### D. AI Mobile
Create virtual agents that can:
- follow a route or waypoint list;
- detect simulated obstacles and stop or re-plan;
- obey configurable virtual traffic rules, geofences, speed limits, and separation constraints;
- explain their selected route and show confidence/uncertainty;
- hand control back to a human operator at any time.

The first AI should be a deterministic baseline (rule-based planner). Later compare classical planning and machine-learning policies in a sandbox. Do not connect the prototype to real vehicles, aircraft, public roads, live traffic-control systems, or flight-control hardware.

## 3. Shared architecture

- **Simulation core:** fixed time-step, deterministic seeds, pause/step/reset.
- **Vehicle models:** separate interfaces for MT, AT, and aircraft; explicit units and coordinate frames.
- **World:** fictional roads, intersections, runways, air corridors, obstacles, weather presets, and test zones.
- **Control layer:** keyboard/gamepad first; accessible remapping and on-screen controls.
- **AI layer:** planner interface, safety envelope, route explanation, human override.
- **Telemetry:** position, orientation, speed, acceleration, control inputs, gear/state, route progress, simulated collisions, and intervention events.
- **Evaluation:** route completion, rule violations, simulated collision/near-miss events, control smoothness, time, and reproducibility.
- **QAN PI integration:** use π-based angular sampling for circular routes, turns, runway/road layout experiments, and 3D scene geometry.

## 4. Research questions

1. How do MT and AT interfaces affect control workload and error patterns in a repeatable simulation?
2. How can aircraft and road-vehicle simulations share a common scene, telemetry, and scenario format while retaining different dynamics?
3. How reliably can an AI mobile agent follow routes, detect obstacles, obey virtual constraints, and request human intervention?
4. How should an operator understand, predict, interrupt, and recover from AI decisions?
5. Which parts of the simulation can be tested with synthetic data and reproducible benchmarks?

## 5. Development phases

### Phase 0 — interface and scenario mock-up
- [ ] Create a shared dashboard with Aircraft / Car MT / Car AT / AI Mobile modes.
- [ ] Add pause, reset, emergency stop, camera view, instrument panel, and keyboard controls.
- [ ] Use fictional maps and deterministic synthetic scenarios.

### Phase 1 — simplified dynamics
- [ ] Implement separate MT and AT state machines.
- [ ] Implement simplified aircraft attitude and waypoint model.
- [ ] Add unit tests for units, gear-state transitions, coordinate transforms, and simulation reset.

### Phase 2 — AI Mobile sandbox
- [ ] Add deterministic waypoint following and obstacle avoidance.
- [ ] Add speed/altitude limits, geofences, separation buffers, and fail-safe stop.
- [ ] Add human override and decision logs.
- [ ] Compare baseline planner performance across fixed synthetic scenarios.

### Phase 3 — research evaluation
- [ ] Define evaluation metrics before running comparisons.
- [ ] Test repeatability across fixed random seeds.
- [ ] Review usability and accessibility with informed participants only after appropriate consent and oversight.
- [ ] Keep all data synthetic until a justified, reviewed data-collection plan exists.

## 6. Safety, ethics, and limitations

- This is a virtual research simulator, not instruction for operating real vehicles or aircraft.
- Do not connect early prototypes to real actuators, vehicles, aircraft, public infrastructure, or operational control networks.
- Simulation outputs are not evidence of real-world vehicle or aircraft safety.
- AI must remain interruptible. Emergency stop and human override must be independent of the learned policy.
- The AI must not claim certainty when sensor inputs are missing or ambiguous; it should slow/stop in the simulation and disclose the missing data.
- Do not train or evaluate with personal location, biometric, health, or identifiable driving data in the public repository.
- Any future hardware-in-the-loop, human-subject, or real-world trial requires a separate risk assessment, qualified partners, appropriate permissions, and applicable ethics/regulatory review.

## 7. Initial acceptance criteria

- Each mode can be paused and reset at any time.
- MT and AT have distinct, testable control/state logic.
- Aircraft attitude and navigation controls are visibly separate from car controls.
- AI Mobile can be overridden and stopped without relying on its own policy.
- All sample scenarios are fictional and reproducible.
- UI clearly labels the environment as simulation-only.

## 8. Prompt for Grok Web Builder / implementation AI

> Add a new project page titled 「航空、車　マニュアルオートマ含め運転モービルシミュレータ」 to QAN Geometry Editor. Build a simulation-only dashboard with four modes: Aircraft, Car MT, Car AT, and AI Mobile. Start with a lightweight 3D fictional test world and keyboard/gamepad controls. Show a clear instrument panel, speed/altitude/heading, gear and clutch state for MT, P/R/N/D for AT, and route/obstacle status for AI Mobile. Include pause, reset, always-visible emergency stop, and human override. Implement AI Mobile first as a deterministic waypoint-following and obstacle-avoidance baseline with virtual speed limits and geofences; log its decisions and explain route choices. Use synthetic data only. Do not connect to real vehicles, aircraft, actuators, public roads, or operational networks. Label all physics and outputs as simplified simulation, not real-world training or safety certification. Add tests for state transitions, coordinate transforms, bounds, emergency stop, and deterministic replay.
