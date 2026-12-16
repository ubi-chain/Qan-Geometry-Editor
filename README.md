# QAN Geometry Editor

Free, quad-first 3D geometry editor and lightweight geometry library using QAN PI concepts. The prototype focuses on editable quad meshes, validation summaries, and exportable reference geometry for a fictional 10 km × 10 km Third-City-inspired environment and a conceptual linear/maglev system.

**Version:** 0.6.0 (prototype)  
**Code license:** MIT  
**Documentation:** CC BY 4.0  
**Author:** Independent Developer

## Features

- Windows desktop app built with Python's standard Tkinter GUI.
- Pure-Python library package: qan_geometry.
- Quad cube, configurable 2D quad terrain grid, and linear guideway reference mesh.
- Basic topology counts: vertices, quad faces, boundary edges, non-manifold edges.
- Export to Wavefront OBJ and QAN Geometry JSON.
- Command-line generator.
- Browser-based Three.js viewers: Tokyo EVA City and West Japan Neo World with QAN PI orbit observation.
- Blender-inspired QAN Studio WebGL workspace with scene collection, object tools, transform gizmos, vertex-level Edit Mesh mode, Blender-style G/R/S, Tab, Shift+D, X/Delete and Ctrl shortcuts, Japanese/English/Chinese/Korean UI switching, prompt-based primitive generation, project save/load, GLB/glTF import/export, OBJ and QAN JSON export.
- Blender add-on: import/export QAN quad-mesh JSON and generate supported geometry from Japanese/English prompts.
- GitHub Actions workflow builds a Windows x64 executable and Python wheel/sdist artifacts.

## Blender integration and prompt generation

Install the add-on from blender/qan_geometry_addon.py:

1. Blender → Edit → Preferences → Add-ons → Install from Disk.
2. Select qan_geometry_addon.py and enable **QAN Geometry Tools**.
3. In the 3D Viewport press N and open the **QAN** tab.
4. Import/export QAN JSON or enter a geometry prompt and choose Generate Geometry from Prompt.

Example prompts:
- 10m cube
- 10km city grid 40x40
- width=10000 depth=10000 cells_x=80 cells_y=80 terrain
- 1km maglev guideway segments=30
- length=2500 rail_width=12 segments=50 linear guideway

The prompt parser is constrained and deterministic. It recognizes cube, quad terrain/grid, and guideway terms with numeric parameters; it is not an LLM and does not execute arbitrary code. See [Blender and Prompt Workflow](docs/blender-and-prompt-workflow.md).

QAN JSON export from Blender preserves quad faces. Non-quad polygons are skipped and reported. Materials, modifiers, UVs, armatures, animation and node graphs are not serialized.

## Run from source

```bash
python -m pip install .
qan-geometry-editor
```

Generate a cube:
```bash
qan-geometry --shape cube --size 10 --output cube.obj
```

Generate the 10 km terrain grid:
```bash
qan-geometry --shape city-grid --format json --output third-city-terrain.json
```

## Build locally on Windows

```powershell
python -m pip install . pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name QAN-Geometry-Editor --collect-all qan_geometry src/qan_geometry_editor/app.py
```

The executable is created at dist/QAN-Geometry-Editor.exe. Windows builds must be produced on Windows; the GitHub Actions workflow does this automatically when manually run or when a v* tag is pushed. Download the workflow artifact from the Actions run.

## Python library

```python
from qan_geometry import cube, grid, validate_mesh, write_obj

mesh = cube(size=12)
print(validate_mesh(mesh))
write_obj(mesh, "cube.obj")

terrain = grid(width=10_000, depth=10_000, cells_x=100, cells_y=100)
```

## QAN Studio — Blender-inspired WebGL editor

Open [QAN Studio](viewer/editor.html) for the dark 3D workspace. It includes a scene collection, object creation, orbit/pan/zoom, move/rotate/scale gizmos, numeric transforms, solid/wireframe/X-Ray display, edge and vertex overlays, click-to-select vertex editing, constrained prompt generation, QAN project save/load, GLB/glTF import/export, and OBJ/QAN JSON export. Face/edge component editing and full Blender parity remain future work. See [Studio editor documentation](docs/studio-editor.md) for setup and limitations.

Run `python -m http.server 8000` from the repository root and visit `http://localhost:8000/viewer/editor.html`. Three.js is loaded from jsDelivr, so an internet connection is required.

## Interactive 3D viewer

A browser scene with procedural Third-City-inspired city blocks, elevated guideway, orbit/pan/zoom controls, speed control and an animated train.

- [Open viewer source](viewer/index.html)
- [Viewer documentation](docs/third-city-maglev-viewer.md)

To preview locally, run python -m http.server 8000 from the repository root and open http://localhost:8000/viewer/. For a public URL, enable GitHub Pages with the repository root as the publishing source.

## Scope and safety

This is an early geometry prototype, not a complete CAD or railway engineering tool. The 10 km terrain grid is a flat reference surface. No geospatial elevation data, rail dynamics, structural analysis, certified clearance calculations, robust self-intersection detection, or engineering validation are included. Linear/maglev assets and the Third-City-inspired setting are fictional visualization references only.

## Roadmap

- Interactive native editor viewport with orbit/pan/zoom and vertex/face selection.
- GLB/glTF import/export and Blender round-trip tests.
- Quad-first primitives, LOD generation, instancing and spatial chunking.
- QAN PI integration through a validated, versioned data schema.
- Robust topology, intersection and clearance checks with documented limitations.

## License

Source code: MIT (see LICENSE). Documentation: CC BY 4.0 (see docs/LICENSE-DOCS.md).


## QAN PI Sunset City reconstruction (people-free)

A procedural Three.js scene reconstructs the supplied sunset-city wallpaper as editable polygonal scene elements, intentionally omitting all people. It includes a polygonal mountain and snow cap, sunset sky, sun, dense city blocks, landmark towers, and an empty observation terrace with railings. QAN PI / tau are used for angular sampling, radial city layout, and orbit calculations.

- [Open the 360-degree WebGL viewer source](viewer/wallpaper-3d.html)
- [Reconstruction notes and controls](docs/sunset-city-reconstruction.md)

Run `python -m http.server 8000` from the repository root and visit `http://localhost:8000/viewer/wallpaper-3d.html`. The page loads Three.js from jsDelivr, so an internet connection is required. This is a stylized interpretation from one 2D image; hidden surfaces and exact depth are inferred, not photogrammetrically recovered.


## Geometry Studio 0.7 — Blender-inspired workflow

The browser-based Studio now includes a Blender-inspired starter set of everyday operations: modal G/R/S transforms with numeric input and X/Y/Z constraints, Numpad orthographic-style views, quick cube add, hide/reveal, Apply Transforms, Origin to Geometry, smooth/flat shading, Mirror X Copy and Array ×3. These are lightweight QAN implementations, not bundled third-party add-ons or a full Blender modifier stack. See [Studio controls and limitations](docs/studio-editor.md).

## Windows executable

A Windows x64 desktop preview build is published from GitHub Actions. After a successful `main` build, download `QAN-Geometry-Editor.exe` from the [latest Windows preview release](https://github.com/ubi-chain/Qan-Geometry-Editor/releases/tag/latest). This desktop executable packages the lightweight Tkinter quad-mesh editor (`src/qan_geometry_editor/app.py`); it is separate from the browser-based Three.js Studio at `viewer/editor.html`. The first launch may be flagged by Windows SmartScreen because the build is not code-signed.


## QAN PI × Tokyo EVA City

Open [Tokyo EVA City 3D Observer](viewer/tokyo-eva-city.html) for a WebGL observation scene with QAN PI elevated ring roads, radial bridges, Tama terrain, and an island inset. The 23-ward boundary shape is loaded from an OSM-derived TopoJSON dataset. Building masses are generated for a lightweight visualization; proposed viaducts are conceptual and are not existing infrastructure. Tama and island geometry is schematic, not at true scale. See [Tokyo EVA City scope and sources](docs/tokyo-eva-city.md).

### QAN PI helpers

The Python package now exposes `PI`, `TAU`, degree/radian conversion, polar coordinates, circular ring sampling, helix sampling, circumference, and circle area.

```python
from qan_geometry import ring_points, helix_points, circle_circumference

ring = ring_points(radius=9000, segments=720, y=2000)
ramp = helix_points(radius=4500, pitch=2200, turns=1.5)
print(circle_circumference(9000))
```

### Latest Windows and GIF release

The GitHub Actions release publishes these assets when the build succeeds:

- `QAN-Geometry-Editor.exe` — lightweight Tkinter quad-mesh desktop editor.
- `QAN-Geometry-Studio.exe` — desktop launcher for the WebGL Studio and Tokyo EVA City observer.
- `QAN-Tokyo-EVA-City.gif` — 24-frame orbit preview.

Download from [Latest QAN Geometry + Tokyo EVA City Release](https://github.com/ubi-chain/Qan-Geometry-Editor/releases/tag/latest). The Studio and city observer require internet access for public CDN libraries and boundary data. The EXEs are unsigned preview builds.


## QAN PI × West Japan Neo World

Open [West Japan Neo World 3D Observer](viewer/west-japan-neo-world.html) for a near-future concept world inspired by **Kyushu, Shikoku and Chugoku**. It includes procedural island silhouettes, instanced city blocks, fictional inter-island maglev corridors, offshore energy structures and a PI-based observation arc. The geography is schematic and the infrastructure is fictional, not a surveyed digital twin or a depiction of existing transport.

- [Open the WebGL observer](viewer/west-japan-neo-world.html)
- [World design, controls and limitations](docs/west-japan-neo-world.md)
- [GIF generator](scripts/generate_west_japan_gif.py)

Run `python -m http.server 8000` from the repository root and visit `http://localhost:8000/viewer/west-japan-neo-world.html`. Three.js loads from jsDelivr, so an internet connection is required.

### Combined camera shortcuts

- `G` fly / translation mode; `R` camera rotation mode.
- Hold `W/A/S/D` to move forward/left/back/right; `Q/E` moves down/up.
- Hold `X`, `Y`, and/or `Z` together with movement keys to constrain movement to selected world axes.
- `Shift` accelerates; `Ctrl` provides precision movement.
- In rotation mode, WASD rotates yaw/pitch and Q/E rolls the camera.
- Right numeric keypad: `7` top, `Ctrl+7` bottom, `1` front, `Ctrl+1` back, `3` right, `Ctrl+3` left, `9` opposite oblique, `5` perspective toggle; `2/4/6/8` orbit in 15-degree steps.

Generate the orbit GIF locally with `python -m pip install Pillow` then `python scripts/generate_west_japan_gif.py`. GitHub Actions also creates the GIF as a release asset when the build completes.


## Blender quick-tools starter set

The QAN Blender add-on includes quick primitive creation (cube, UV sphere, plane and quad grid), apply transforms, bevel modifier, subdivision-surface modifier, and smooth shading, alongside QAN JSON import/export and constrained prompt-to-mesh generation. Install `blender/qan_geometry_addon.py` from Blender Preferences → Add-ons → Install from Disk, then use the QAN tab in the 3D Viewport sidebar. These are a small native Blender starter set, not a bundle of third-party plugins.


## OZ MAIN AREA × SPORTS ARENA — DEMO v0.2

An integrated Three.js virtual-world scene combining the OZ economy / social main area with a large sports and live-event arena. The scene unifies its procedural 3D geometry, canvas-generated architectural textures and real-time animation: central OZ tower, arena bowl and roof, illuminated district towers, sky bridges, orbital transit rings, moving traffic capsules and animated arena pulse rings.

- [Open OZ 3D WebGL demo](viewer/oz-main-area-sports-arena.html)
- [Design, controls and limitations](docs/oz-main-area-sports-arena.md)
- Controls: left-drag orbit, wheel zoom, right-drag pan, double-click reset; MOTION and LABELS toggles.
- Windows launcher: `QAN-OZ-World.exe` (built by GitHub Actions and included in the latest release after a successful workflow).

Run `python -m http.server 8000` from the repository root and open `http://localhost:8000/viewer/oz-main-area-sports-arena.html`. Three.js and OrbitControls load from jsDelivr, so an internet connection is required. This is a procedural fan-concept scene, not an official or surveyed reconstruction.

## GEO STUDIO — Social Rehabilitation concept

A beginner-friendly concept for connecting 3D regional maps with community learning, SST practice, and access to local support. The social rehabilitation modules are a proposed development direction; they are not a currently certified medical or welfare service.

- [Open the easy Japanese user guide](docs/social-rehabilitation-quickstart.md)
- GEO WORLD: explore public regional maps and community resources.
- VIRTUAL DAYCARE: proposed online group and community activity spaces.
- SST LAB: proposed practice for conversation, problem-solving, and daily-life skills.
- LEARNING / RURAL WORK: proposed IT, 3D, agriculture, and local-learning activities.
- SUPPORT NETWORK: proposed directory and referral links to qualified local services.

The design prioritizes low-bandwidth access, 2D fallback, optional audio/text participation, privacy, consent, and the ability to pause or leave activities. It does not provide diagnosis, treatment, emergency response, or replace in-person professional support. Any real medical or disability-welfare service must be operated by an appropriately licensed/designated provider and meet the applicable staffing, privacy, safety, and reimbursement requirements.

## QAN PI Human Form & Neural Studio (experimental)

A non-nude adult-avatar concept for editable human-form geometry with schematic skeleton, vascular, and nervous-system overlays. The prototype and documentation distinguish visual placeholders from validated anatomy and do not claim genome-based identity reconstruction or brain/consciousness transfer.

- [Human-form and neural-studio specification](docs/qan-pi-human-form-neural-studio.md)
- [Versioned human-scene transfer schema](examples/qan-pi-human-model-transfer.schema.json)

The JSON format transfers local scene parameters and synthetic geometry settings only. It is not a format for genomes, medical records, biometric identity, neural recordings, memories, or consciousness. See the specification for privacy, scientific limits, and the implementation-agent prompt.



## Beyond VR — deep-learning research starter

The Beyond VR research starter provides a reproducible PyTorch baseline using **synthetic task telemetry only**. It generates simulated low/medium/high task-difficulty labels and trains a small MLP; the resulting metrics describe agreement with the simulator, not real human cognition or clinical workload.

- [Research plan, setup and safety boundaries](research/beyond-ml/README.md)
- [Synthetic dataset generator](research/beyond-ml/scripts/generate_synthetic_tasks.py)
- [PyTorch baseline trainer](research/beyond-ml/scripts/train_workload_baseline.py)
- [Reproducible run configuration](research/beyond-ml/configs/beyond-ml-baseline.json)

Run with Python 3.10+ and PyTorch installed:

```bash
python scripts/generate_synthetic_tasks.py --output data/synthetic_tasks.csv --rows 5000 --seed 42
python scripts/train_workload_baseline.py --csv data/synthetic_tasks.csv --epochs 20 --seed 42
```

Do not commit generated datasets, checkpoints, or personal/sensitive data. This baseline does not infer thoughts, diagnose mental states, transfer memories or consciousness, or model biological regeneration. See the research README for validation requirements and the next milestones.

## Beyond VR — physical movement rehabilitation research

Beyond VR is being extended as a **research prototype for clinician-approved physical movement practice** in virtual environments. The initial design includes seated and low-motion modes, participant-controlled pause/stop, configurable movement bounds, rest prompts, accessibility controls, and synthetic motion data for testing.

- [Physical movement rehabilitation design and safety plan](docs/beyond-vr-rehabilitation.md)
- [Deep-learning synthetic baseline and research boundaries](research/beyond-ml/README.md)

This is not a medical device or treatment protocol. It does not prescribe exercises, diagnose impairment, determine whether a person is safe to stand, or automatically increase exercise intensity. Any participant-facing rehabilitation study requires qualified professional oversight, appropriate consent and ethics review, and validation of the sensors and software. The first implementation must work without a camera, cloud service, or ML model.

## Research support and crowdfunding

QAN Geometry Editor, QAN PI and the Beyond VR research prototypes are independent, early-stage research and software projects. Contributions are voluntary and help support open development, documentation, testing and accessible prototypes.

**PayPal support contact:** [haruki.2000495@gmail.com](mailto:haruki.2000495@gmail.com)

**How to send support directly through PayPal:** 1. Open PayPal and sign in. 2. Choose **Send** / **Send and Request**. 3. Enter `haruki.2000495@gmail.com` as the recipient. 4. Before confirming, check that PayPal displays the intended recipient and review the amount, currency, fees and payment type. 5. Complete the transfer only if all details are correct. The recipient must be able to receive payments at this email address through their PayPal account. Availability, fees, currency conversion and payment protections can vary by country and transaction type. GitHub does not process the payment; do not send cash, passwords, verification codes or sensitive personal/medical data.

The project maintainer describes their background as independent study of veterinary medicine, surgery and anatomy through books. This is a self-directed learning and research effort; it does not claim a medical, veterinary or surgical license, institutional appointment, or clinical qualification.

Funding does not purchase medical advice, clinical services, guaranteed research outcomes, ownership of the project, or investment returns. The project is experimental; scientific claims and prototypes are subject to validation. Do not send personal medical records, genetic data, biometric data or other sensitive information by email.

See [Research support and scope](docs/research-support.md) for project areas, use of contributions and limitations.



## Beyond VR — camera-free movement practice prototype

Open [Beyond VR Movement Practice Sandbox](viewer/beyond-vr-rehab-prototype.html) for a browser-based 3D demonstration with a seated/supported mode, adjustable visual movement range, gentle synthetic arm motion, speed control, rest reminders, and pause/stop controls. It uses no camera, microphone, wearable, account, or personal sensor data.

This is a software interaction prototype only—not a medical device, treatment plan, exercise prescription, or validated rehabilitation system. The standing option is visualization only; do not use it as a prompt to stand or move. Any real-world use must follow an individualized plan and limits set by a qualified professional. Stop for pain, dizziness, breathlessness, chest discomfort, unusual weakness, numbness, or loss of balance. The animation is synthetic and does not assess a person's movement or health.

- [Research design and safety plan](docs/beyond-vr-rehabilitation.md)
- [Deep-learning research starter](research/beyond-ml/README.md)


## 運転モービルシミュレータ — 航空・車両（MT／AT）とAIモービル

A research prototype concept for three distinct simulation modes: aircraft, manual-transmission cars (MT), and automatic-transmission cars (AT). The AI Mobile instructor explains synthetic simulator state and offers bounded practice scenarios; it does not control real vehicles or aircraft and does not provide certified training.

- [Research plan, architecture, safety boundaries and Grok Web Builder prompt](docs/driving-mobile-simulator.md)

The staged plan begins with a fictional closed environment, keyboard/gamepad inputs, simplified vehicle dynamics, pause/reset, and synthetic telemetry. MT clutch/gear behavior and AT selector behavior are modeled separately. Aircraft controls and instruments are simplified educational visualizations. No real vehicle, aircraft, external hardware, camera, microphone, location or personal data integration is included.


## QAN Mobile Simulator — Aircraft, Car MT/AT and AI Mobile

A simulation-only research track for aircraft operation, manual-transmission (MT) and automatic-transmission (AT) cars, and AI-controlled mobile agents. The initial browser demo provides mode switching, basic virtual controls, instrument readouts, pause/reset and emergency stop. AI Mobile is currently a simple waypoint-following demonstration, not a validated autonomous-driving or flight-control system.

- [Open QAN Mobile Simulator demo](viewer/qan-mobile-simulator.html)
- [Research plan, architecture, safety boundaries and Grok prompt](docs/qan-mobile-simulator.md)

All scenarios are fictional and virtual. Do not connect the prototype to real vehicles, aircraft, actuators, public roads or operational control networks. Outputs are not real-world driving/flight instruction or safety certification.


## Contributing

University collaborators and other contributors can participate through GitHub Forks and Pull Requests. Direct write access requires an invitation to the collaborator's exact GitHub username. See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow, review expectations, and research safety boundaries.


## Modular Gel–Microbot Interface — speculative concept

A non-biological QAN Studio visualization explores a hypothetical orally administered gel carrier, semiconductor-like material properties, and Jenga-like reconfigurable micro-robot modules. All biological integration and medical use remain unvalidated research questions; the viewer is an abstract geometry metaphor only.

- [Open Modular Gel–Microbot Concept Studio](viewer/modular-gel-microbot-concept.html)
- [Research concept, feasibility questions and safety boundaries](docs/modular-gel-microbot-interface.md)

This is not a drug, treatment, implant, or medical device. No ingestion, injection, implantation, human/animal testing, manufacturing, dosing, or patient-specific anatomical planning is supported. Do not infer universal applicability across medical specialties; each potential use would require independent evidence and specialist/regulatory review.
