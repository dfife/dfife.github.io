# IO Framework Observational Conventions

**Version 1.0 — May 2026**

David Fife, Independent Researcher
[david@fife.cc](mailto:david@fife.cc) · [https://dfife.github.io](https://dfife.github.io)
[https://zenodo.org/communities/interior-observer/](https://zenodo.org/communities/interior-observer/)

---

## Purpose

This document specifies the observational central values, uncertainties, and external-code output conventions used across all Interior Observer Cosmological Framework papers. All papers reporting σ-deviations against observation cite this document for their observational denominators and external-code output choices.

The goal is to prevent silent convention drift between papers and to give external reviewers a single source of truth for how the framework computes its σ-comparisons.

---

## Why this document exists

The framework was developed paper-by-paper across multiple sessions, and observational compilations evolved over the development period. Several papers inherited slightly different observational denominators or read different output indices from external BBN codes. A May 2026 audit identified one such drift (PRyMordial output index 4 vs index 3 for Y_p) that propagated across Papers 19, 20, 21, 22, and Paper 25 support scripts before being caught.

This document establishes the standard going forward. Affected papers have been corrected to match this standard.

---

## BBN observable conventions

### Y_p (primordial helium mass fraction)

**External code output:** `obj.YPCMB()` or equivalently `PRyMresults()[3]` from PRyMordial.

**Do not use:** `PRyMresults()[4]` (this is YPBBN, the helium fraction at the end of BBN, before post-BBN processing including e⁺e⁻ annihilation effects). YPBBN is the wrong quantity to compare against any observational compilation, because all Y_p observations are made downstream of BBN and are calibrated to YPCMB-equivalent quantities.

**Observational central value:** Y_p,obs = 0.245

**Observational uncertainty:** σ(Y_p) = 0.004

**Source of observational compilation:** Aver et al. 2015 (JCAP 07, 011) statistical + systematic combined uncertainty band. PRyMordial wrapper convention as adopted in Paper 24 v2.2.

**σ formula:** σ(Y_p) = (Y_p,predicted − 0.245) / 0.004

### D/H (deuterium-to-hydrogen ratio)

**External code output:** PRyMordial primary D/H output (PRyMresults default for D/H).

**Observational central value:** D/H,obs = 2.527 × 10⁻⁵

**Observational uncertainty:** σ(D/H) = 0.030 × 10⁻⁵

**Source of observational compilation:** PRyMordial internal compilation, Cooke et al. 2018 / Pitrou et al. 2018 lineage.

**σ formula:** σ(D/H) = (D/H,predicted − 2.527 × 10⁻⁵) / (0.030 × 10⁻⁵)

### Li-7 / H (primordial lithium-7 abundance)

**External code output:** PRyMordial primary Li-7/H output.

**Observational central value:** Li-7/H,obs = 1.58 × 10⁻¹⁰

**Observational uncertainty:** σ(Li-7) = 0.31 × 10⁻¹⁰

**Source of observational compilation:** Sbordone et al. 2010 / Spite plateau lineage as carried in PRyMordial. Used in Paper 24 v2.2.

**σ formula:** σ(Li-7) = (Li-7/H,predicted − 1.58 × 10⁻¹⁰) / (0.31 × 10⁻¹⁰)

---

## BBN input conventions

### Baryon density

**ω_b h² used as PRyMordial input:** 0.02108 (Paper 22 wrapper convention; consistent with framework projection from M_U through the Rosetta identity).

### Effective neutrino number

**N_eff used as PRyMordial input:** 3.044 (standard SM value; PRyMordial-default).

### CMB temperature / thermal input convention

**Local thermal scale used as PRyMordial input:** 2.6635 K (IO local `T_IO` branch convention). The observed CMB temperature is no longer counted as an independent IO prediction; FIRAS supplies the empirical observer-side thermal datum used to fix the readout normalization in the Paper 17 vNext convention.

### η₁₀ (baryon-to-photon ratio)

**η₁₀ derived from ω_b h² and the local thermal input above:** 6.183 × 10⁻¹⁰ (computed by PRyMordial from inputs).

---

## H₀ observable conventions

### Baseline IO prediction

**H₀,Kerr scoped = 62.96277381531285 km/s/Mpc** (Q43 scoped bare-torsion/global-readout result). No full Kerr observer-projection H₀ is currently banked. The historical 67.58 km/s/Mpc projection package is quarantined by Q44/Q45 as branch-mixed/fitted for active use.

### Observational comparison values used in Paper 34

| Method | Measured value | Source |
|--------|----------------|--------|
| Planck CMB | 67.4 ± 0.5 | Planck Collaboration 2020 |
| SH0ES Cepheid+SN Ia | 73.0 ± 1.0 | Riess et al. 2022 |
| TRGB direct | 70.39 ± 1.94 | Freedman et al. 2024 |
| TRGB+SN ladder | 73.18 ± 0.88 | Carnegie-Chicago Hubble Program |
| TDCOSMO lensing | 71.6 ± 3.6 | TDCOSMO Collaboration 2025 |
| GW standard sirens | 69.9 ± 4.1 | LIGO/Virgo/KAGRA combined |
| Cosmic chronometers | 35-point compilation | Jia et al. 2025 (MNRAS 542, 1063) |

---

## CMB and large-scale structure observable conventions

### Spectral index

**n_s,obs:** 0.9649 ± 0.0042 (Planck 2018, primary CMB-only constraint).

### Scalar amplitude

**A_s,obs:** 2.100 × 10⁻⁹ ± 0.030 × 10⁻⁹ (Planck 2018, primary CMB-only constraint, A_s × e^(−2τ) form per Paper 26 boundary state derivation).

### S₈

**S₈,obs:** 0.776 ± 0.017 (DES Y3 + KiDS-1000 weighted average per Paper 31 / 32 framing).

---

## Framework-internal constants (not observational, but standardized)

This table lists symbolic definitions and historical benchmark inputs used in the comparison chains. Numerical values from the Paper 1 and Q39 calculations retain their original mass assumptions.

| Constant | Value | Source |
|----------|-------|--------|
| M_U | M_U > 0 | Matched exterior gravitational mass, kept symbolic. The historical 4.50 × 10⁵³ kg input is retired from active premise use. See the [December 2026 note](#premise-3-revision--justification-note-december-2026). |
| γ_BI | 0.2375 | LQG external (Bekenstein-Hawking entropy fit) |
| r_s | 2GM_U/c² (historical example 6.685 × 10²⁶ m) | Schwarzschild radius |
| R_U | 4.302281527351925 × 10²⁶ m | Historical Q39 comparison, DERIVED/CONDITIONAL_VERIFIED |
| x = r_s/R_U | 1.5534883525673302 | DERIVED/CONDITIONAL_VERIFIED, R_U.BARYON_PHOTON_INVENTORY.Q39 |
| K_gauge = ln(1+γ²) | 0.054873 | Derived (Paper 10/18) |
| ⟨K⟩ = ln Δ | 1.72704 | Derived (Paper 18, CMP theorem) |
| Δ = x⁴(1+γ²) | 5.6240 | Derived (Paper 9 / Paper 10) |
| f_Γ = 1/(1+γ²) = e^(−K_gauge) | 0.9466 | Derived (Paper 32) |

### Premise 3 Revision & Justification Note (December 2026)

The IO paper series used an early working estimate of 4.50 × 10⁵³ kg, corresponding to a Schwarzschild radius r_s ≈ 70.6 billion light-years (Gly). The estimate was motivated by the scale of the observable universe, whose present particle horizon is about 46.5 Gly in standard cosmology. The particle horizon measures how far signals could have traveled since the early universe. Identifying it with a parent black hole’s event horizon or with the curvature radius of a closed slice requires a separate physical argument.

The historical mass gives a concrete test of those added assumptions. On a present round closed FLRW slice, R₀ = c/(H₀√|Ωₖ,₀|). At H₀ = 67.4 km/s/Mpc, requiring R₀ ≤ r_s with the old mass implies |Ωₖ,₀| ≥ 0.042. Requiring that the same parent mass also bound homogeneous dust out to the equator gives |Ωₖ,₀| ≥ 0.156 at Ω_d,0 = 0.30. These are two conditional floors. Both exceed the small curvature inferred by Planck cosmic microwave background data with baryon acoustic oscillations (BAO) in nonflat ΛCDM, Ω_K = +0.0007 ± 0.0019 (68%). DESI DR2 also reported no significant preference for nonzero curvature in its fits. [Planck 2018, Eq. (47b)](https://arxiv.org/pdf/1807.06209#page=42) · [DESI DR2 BAO and cosmological constraints](https://arxiv.org/abs/2503.14738)

P3 now keeps M_U > 0 symbolic. It denotes the matched exterior gravitational mass, using the Schwarzschild mass on the Schwarzschild-bound branch and M_ADM = M_U on the Kerr-bound branch. The interior observations used here supply no direct exterior mass measurement. In the equatorial dust comparison, at fixed H₀ and dust density fraction the curvature floor scales as M_U⁻²⁄³. A near-flatness bound can therefore give a conditional lower mass threshold while leaving the actual mass undetermined.

The following conservative lower bounds assume a present round closed FLRW slice and H₀ = 67.4–73.0 km/s/Mpc. The curvature ceilings are reference inputs. They carry no confidence level of their own.

- Radius containment (R₀ ≤ r_s): M_U ≥ 1.34 × 10⁵⁴ kg at |Ωₖ,₀| ≤ 0.0040 and M_U ≥ 1.90 × 10⁵⁴ kg at |Ωₖ,₀| ≤ 0.0020.
- Equatorial dust budget: if Ω_d,0 = 0.30–0.315 is homogeneous pressureless matter and its Misner–Sharp mass contribution at the equator is bounded by M_U, then M_U ≥ 1.48 × 10⁵⁶ kg at |Ωₖ,₀| ≤ 0.0031 and M_U ≥ 2.86 × 10⁵⁶ kg at |Ωₖ,₀| ≤ 0.0020.

These comparisons use spherical geometry and apply to slow-spin Kerr at leading spherical order if the same radius and mass identifications hold. Finite spin requires its own geometric comparison. The benchmarks depend on the slice, matter allocation and observational calibration. Earlier calculations retain 4.50 × 10⁵³ kg within their original scope and require revalidation for a different mass.

---

## Citation

Papers in the IO Framework series cite this document at the location where the first σ-comparison appears, typically:

> Observational denominators and external-code output conventions follow IO Framework Observational Conventions v1 [reference].

In the bibliography:

> Fife, D. (2026). IO Framework Observational Conventions, v1.0. https://dfife.github.io/data/observational_conventions_v1.md

---

## Version history

**v1.0 (May 2026):** Initial release. Established YPCMB (PRyMordial index 3) as the standard Y_p output. Documented BBN, H₀, CMB observational denominators in current use across the framework. Established as the standard convention following the May 2026 audit that identified the YPBBN→YPCMB index error in Papers 19, 20, 21, 22, and Paper 25 support scripts.

---

## Future updates

This document is versioned. Material updates to observational compilations or external-code output conventions will increment the version number. Papers should cite the version they used; subsequent updates do not retroactively change earlier papers' σ-values unless those papers are explicitly republished citing the newer convention version.
