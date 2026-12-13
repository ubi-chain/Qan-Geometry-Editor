# QAN PI Human Form & Neural Studio — Prototype Specification

**Status:** concept / educational visualization prototype  
**Related prototype:** `viewer/qan-pi-human-form-studio.html` (to be added after the local prototype is reviewed and committed)

## Purpose

This project extends QAN PI from procedural geometry into an editable, non-nude adult human-form visualization. The current prototype concept includes separate adult feminine-presenting and masculine-presenting clothed avatars, adjustable proportions, and optional schematic overlays for bones, arteries/veins, and nerves.

The aim is to create a revisable research interface—not to define a single ideal body or claim that one appearance is universally preferred. Any future “average appearance” feature must be based on a clearly described, consented, representative dataset, report sampling limits, and preserve individual variation rather than treating demographic averages as a prescription.

## Prototype layers

- **Appearance:** adult, clothed avatars; editable height, body proportions, shoulder width, face width, hairstyle and clothing.
- **Skeleton:** simplified educational bone overlay.
- **Vascular system:** simplified artery/vein paths, visually distinguished and labelled as schematic.
- **Nervous system:** simplified central/peripheral nerve paths.
- **Brain/network concept:** abstract node-and-edge visualization only; not a brain scan or a model of a person's memories.
- **QAN PI geometry:** parameterized mesh generation and reproducible scene settings.

## Model-data transfer

Use a versioned, portable JSON document to move *scene parameters* between the browser prototype, QAN PI tools, and future model adapters. The JSON stores geometry and display settings, not a person's genome, medical record, biometric identity, neural recordings, memories, or consciousness.

Recommended pipeline:

1. User changes a visible parameter in the editor.
2. The application validates the value against the schema.
3. The scene is serialized to a local JSON project file.
4. An explicit export/import action transfers the project to another compatible tool.
5. The receiving tool checks the schema version and reports unsupported fields before applying changes.

Do not silently upload personal or biometric data. Any future cloud transfer requires explicit consent, encryption in transit and at rest, access controls, deletion/export controls, and a documented retention policy.

## Example project fields

- `schema_version`: format version.
- `generator`: QAN PI generator identifier and version.
- `avatar`: presentation style, proportions, clothing and hair parameters.
- `layers`: visibility flags for skeleton, vascular, nervous and abstract brain-network layers.
- `geometry`: mesh resolution and deterministic generation parameters.
- `provenance`: whether a value is user-edited, synthetic, or derived from a consented dataset.

## Scientific and ethical limits

- This is not a clinically validated anatomical model and must not be used for diagnosis, treatment, surgery, or medical decision-making.
- Anatomical overlays are schematic unless replaced with licensed, validated anatomical assets and reviewed by qualified specialists.
- A genetic sequence does not provide a reliable blueprint for reconstructing a person's memories, personality, or consciousness.
- Whole-brain data transfer or consciousness transfer is not an established capability. Treat it as a speculative research question, not a promised feature.
- “Average attractiveness” is not a single objective biological value. Research must separate observer preference, cultural context, age range, sampling method, and uncertainty.
- Use adult avatars only; keep the default presentation clothed and non-explicit.

## Next implementation steps

1. Add an export/import panel for the versioned JSON project format.
2. Add schema validation and a visible compatibility report.
3. Add editable facial controls (jaw, cheek, eye spacing, nose, mouth) and hair/clothing options.
4. Replace placeholder anatomy with properly licensed educational assets and clear source attribution.
5. Add reproducible QAN PI mesh generation and GLB/glTF export.
6. Add tests for round-trip export/import and unsupported schema versions.

## Prompt for an implementation agent

> Extend the existing QAN PI WebGL human-form prototype without removing its current controls. Keep both avatars adult, clothed, and non-explicit. Add a versioned JSON project export/import workflow with schema validation, compatibility warnings, and local-first storage. Store only scene parameters and synthetic geometry; do not collect or transmit genome, medical, biometric, neural-recording, memory, or identity data. Add editable face/hair/clothing controls and clearly labelled schematic skeleton, artery/vein, and nerve layers. Preserve individual variation; do not encode a universal beauty standard. Add QAN PI mesh regeneration, GLB/glTF export, and round-trip tests. Clearly distinguish educational visualization from clinically validated anatomy and speculative brain-data-transfer research.
