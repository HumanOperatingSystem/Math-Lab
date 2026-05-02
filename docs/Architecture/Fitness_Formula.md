Technical Design Document: Fitness & Scoring Functions
1. Scope and Purpose
This document defines the mathematical evaluation metrics used to quantify "Life" within the system. It separates the fitness requirements for individual Modules (Library components) and Organisms (Macro-assembly).
2. Global Metric: The Survival Filter (The Binary Pass/Fail)
Every formula, regardless of type, must pass this filter before any fitness scoring occurs:
Validity: No NaN or Inf values in the output array.
Non-Zero: 
∑∣f(x,y,z,t)∣>ϵ
∑∣f(x,y,z,t)∣>ϵ
 (The organism must occupy physical space).
Stability: Variance of the field over time must be within defined physical bounds (prevents "Exploding" structures).
3. Modular Fitness (Grid 2 Scoring)
Each module type is evaluated against a specialized metric to ensure it excels in its specific biological role.
Skeleton (S) Fitness (
Fs
F
s
​
):
Metric: Structural Sparsity & Symmetry.
Formula: 
Fs=11+entropy(f)×symmetry_score
F
s
​
=
1+entropy(f)
1
​
×symmetry_score
Goal: Discourage noise (white noise) and reward localized, geometric structure.
Heart (H) Fitness (
Fh
F
h
​
):
Metric: Periodicity & Limit Cycles.
Formula: 
Fh=Autocorrelation(f,τ)
F
h
​
=Autocorrelation(f,τ)
 where 
τ
τ
 is the pulse frequency.
Goal: Reward stable, repeating oscillations.
Brain (B) Fitness (
Fb
F
b
​
):
Metric: Trajectory Variance.
Formula: 
Fb=1N∑∣∣∇f(t)−∇f(t−1)∣∣2
F
b
​
=
N
1
​
∑∣∣∇f(t)−∇f(t−1)∣∣
2
Goal: Reward non-linear, unpredictable, yet continuous movement patterns.
4. Macro Fitness (Grid 3 Scoring)
The fitness of an integrated organism is a composite score that validates the synergy of the triad.
Fitnessmacro=w1(Fentropy)+w2(Fvariance)−w3(Fjitter)
Fitness
macro
​
=w
1
​
(F
entropy
​
)+w
2
​
(F
variance
​
)−w
3
​
(F
jitter
​
)
Fentropy
F
entropy
​
 (Complexity): Shannon entropy of the combined field. Rewards structural richness.
Fvariance
F
variance
​
 (Metabolism): Standard deviation of the field over the lifecycle 
t0→tend
t
0
​
→t
end
​
. Rewards active "behavior."
Fjitter
F
jitter
​
 (Structural Integrity): The derivative of the surface edges 
∂∂t(boundary)
∂t
∂
​
(boundary)
. Penalizes "flickering" or unstable boundaries.
5. Scoring Implementation Logic
Normalization: All scores are normalized to a range of 
[0.0,1.0]
[0.0,1.0]
.
Weighting: 
w1,w2,w3
w
1
​
,w
2
​
,w
3
​
 are hyper-parameters.
Initial config: 
w1=0.4,w2=0.4,w3=0.2
w
1
​
=0.4,w
2
​
=0.4,w
3
​
=0.2
.
Execution:
Chaos Grid: The scoring is light (Existence/Stability).
Library Grid: Scoring is deep (Module-specific fitness).
Miracle Grid: Scoring is exhaustive (Macro-fitness including long-term temporal consistency).


6. The "Miracle" Threshold
An organism is classified as a "Miracle" and promoted to the permanent archive if:
Fitnessmacro>0.85
Fitness
macro
​
>0.85
 for a continuous duration of 
Tlife=500
T
life
​
=500
 frames.
The organism exhibits no ComputationOverflowException during the lifecycle.

Status: This document establishes the "Selection Pressure" for the evolutionary system. The pipeline uses these formulas to purge failures and promote successes.




