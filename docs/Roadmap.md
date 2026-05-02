# Evolved Roadmap: Open-Loop Discovery Engine

This document outlines the upgrade path for the Math Life engine to support the **3-Grid Open-Loop Evolutionary Pipeline**. This strategy ensures maximum diversity by isolating pure discovery from genetic refinement.

---

## Slice 1: Core Ontology & Schema Upgrade
**Objective:** Update the data models and database to support lineage and dynamic operations.
- [ ] **Organism Evolution:** Add `lineage_type` (VOID, HYBRID, PERMUTATION) and `parent_ids` to the `Organism` class.
- [ ] **Dynamic Evaluator:** Refactor `Organism.evaluate()` to use a configurable interaction function (e.g., allow `(S+H)*B` as an alternative to `(S*H)+B`).
- [ ] **Database Migration:** Update `miracles` table with `lineage_type` and `parent_ids`. Expand `combinations_log` to include `operator_configuration`.
- [ ] **Verification Milestone:** Unit test verifying that an organism can be serialized with a non-standard operator and correctly reconstructed from the DB.

## Slice 2: The Void (Grid 1 - Pure Discovery)
**Objective:** Establish the unpolluted primordial search engine.
- [ ] **Stochastic Isolation:** Ensure Grid 1 generation uses *zero* data from the database (no feedback loop).
- [ ] **Continuous Search:** Implement the 27-slot random search loop where every slot is a complete triad (S, H, B).
- [ ] **Automatic Serialization:** Implement the 200-frame viability check for promotion from the Void to the Pantheon pool.
- [ ] **Verification Milestone:** Observe Grid 1 in headless mode for 1000 frames; verify that "Pure Discoveries" are being saved to the DB without any external genetic influence.

## Slice 3: The Pantheon (Grid 2 - The Champion Archive)
**Objective:** Create the curated Gene Pool for genetic engineering.
- [ ] **Archive Management:** Implement a service to query the top 27 `LINEAGE_VOID` organisms by composite fitness.
- [ ] **Steady-State Display:** Map these 27 champions to the central visual arena (Grid 2).
- [ ] **Gene Pool Provider:** Create an interface for the Laboratory to pull parent genetic material from this grid.
- [ ] **Verification Milestone:** Verify that Grid 2 correctly displays the historical best discoveries even after a system restart.

## Slice 4: The Laboratory (Grid 3 - Breeding & Refinement)
**Objective:** Implement the genetic engineering and breeding logic.
- [ ] **Crossover Engine:** Develop the "Tree Swapping" logic to take two Grid 2 parents and swap AST branches to create `LINEAGE_HYBRID` offspring.
- [ ] **Permutation Engine:** Implement the "Operator Shuffling" logic to test different permutations of (S, H, B) interactions.
- [ ] **Parametric Mutator:** Integrate a focused mutation step for Grid 3 that fine-tunes numerical constants of offspring.
- [ ] **Master Miracle Logic:** Implement logic to detect if a hybrid/permutation outperforms its pure ancestors and flag it as a "Master Miracle."
- [ ] **Verification Milestone:** Demonstrate a hybrid organism in Grid 3 that shares structural traits with two specific parents from Grid 2.

## Slice 5: Advanced Visualization & Lineage Tracking
**Objective:** Provide visual clarity for the open-loop flow.
- [ ] **Visual Distinction:** Apply unique color profiles to Grids (e.g., Grid 1: Cyan/Cool, Grid 2: Gold/Champion, Grid 3: Red/Experimental).
- [ ] **Lineage Snapshots:** Create a UI overlay or metadata log that shows the "Family Tree" (Parent UUIDs) for any organism in Grid 3.
- [ ] **Wireframe Reinforcement:** Ensure the 3x3x3 laboratory boxes are visually distinct to represent the linear flow (Left -> Middle -> Right).
- [ ] **Verification Milestone:** Final integrated launch showing the complete lineage flow from random spark to engineered master miracle.

---

## Implementation Constraints Checklist
- [ ] **Open-Loop Enforcement:** No data from Grid 2/3 allowed to enter Grid 1 generation.
- [ ] **Permutation Support:** Grid 3 must test at least 3 variations of operator order.
- [ ] **Lineage Integrity:** Every organism in Grid 2 and 3 must trace back to a Grid 1 ancestor.

---

## Clarifications Needed
1. **Crossover Strategy:** Should crossover happen between same-type modules (Skeleton-to-Skeleton) or is cross-module swapping (Skeleton-to-Heart) permitted for "Extreme Evolution"?
2. **Permutation Set:** Beyond `(S*H)+B` and `(S+H)*B`, are there other specific operator sets requested for Grid 3?
3. **Breeding Rate:** How frequently should Grid 3 refresh its offspring (e.g., one new hybrid per X seconds)?
