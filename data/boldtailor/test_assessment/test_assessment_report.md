# Test Suite Quality Audit (`assess-tests`)

**Scope:** All 107 test files (`tests/**/test_*.py`) — **1,352 test functions** (30,891 lines).  
**Criteria:** `assess-tests` Criterion 1 (**Performative vs real**) and Criterion 2 (**Name length**).  
**Mode:** Read-only audit; no files were modified.

> [!IMPORTANT]
> **Summary:** **660 issues** across 1,352 tests — **92 to drop** (performative only), **528 to rename** (name only), and **40 both** (**132 performative total [9.8%]**, **568 renames total [42.0%]**, **692 clean [51.2%]**).
>
> **50 of 107 files** have zero performative tests, and **8 files** have zero issues of either kind.

## Complete Verdict Logs

- **Full 1,352-test log (exact `assess-tests` format):** [assess_all_verdicts.md](./assess_all_verdicts.md)
- **Flagged-only log (660 issues across 99 files):** [assess_issues_only.md](./assess_issues_only.md)
- **Structured JSON output:** [assess_results.json](./assess_results.json)

---

## Key Highlights & Patterns

> [!WARNING]
> **Vacuous test found:** [`test_notes_are_only_for_automatic_detection`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py#L103) passes `trial_type=["face", "house"] * 3`, which already produces `task_model_notes(...) == []` under automatic detection (verified 10 lines earlier at [L90-L93](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py#L90-L93)). It therefore does not actually test whether explicit modulators suppress detection notes — consider fixing it with a binary/ambiguous input that *does* emit notes automatically, rather than merely dropping it.

### Highest-concentration files for performative tests

1. [test_denoising.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py) — **10 / 46** (signature/default inspection, `isinstance` guards, private `_assemble`/stage records, dataclass layout checks)
2. [test_regularizers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py) — **7 / 8** (hardcoded strategy constants, internal dict lookup, AST/grep source style checks, duplicate grid validation)
3. [test_cli.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py) — **7 / 36** (duplicate validation/error-exit/round-trip cases already covered in `test_run.py`, `test_settings.py`, and parser round-trip tests)
4. [test_numerics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py) — **6 / 20** (single-design checks fully subsumed by property tests in [test_numerics_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics_properties.py))
5. [test_denoising_gate.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py) — **6 / 34** (pass-through validator checks, signature defaults, and assertions subsumed by `test_f_statistics_match_the_stacked_oracle`)
6. [test_single_trial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py) — **4 / 20** (`TypeError` on retired kwargs, trivial default, tautological wrapper-vs-private comparison)
7. [test_denoising_validation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py) — **4 / 12** (fixture-only checks and static docs/license text assertions)
8. [test_removed_shims.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py) — **2 / 2** (`hasattr` / `ModuleNotFoundError` checks for deleted legacy symbols)

### Recurring performative themes across the suite

- **Cross-entry-point duplicates (~55 tests):** Repeating the same invariant or error case already covered by an oracle or property test (e.g., `test_numerics.py` vs `test_numerics_properties.py`, `test_cli.py` vs `test_run.py`/`test_settings.py`, `test_denoising_gate.py` vs its stacked oracle).
- **Implementation/private-structure pinning (~35 tests):** Testing private helpers (`_assemble`, `_fit_run`, `_fit_glms`, `_bodies`, `_standard_glm`), AST/grep checks (`test_regularizers.py`), function identity checks (`is`), or `inspect.signature` defaults.
- **Retired-kwarg / Python built-in checks (~15 tests):** Asserting `TypeError` for removed/nonexistent kwargs, `isinstance` guards, `dataclass(eq=False)` / `frozen=True` flags, or `hasattr` absence checks.
- **Fixture-only / static metadata checks (~10 tests):** Testing synthetic test fixtures without calling production code (`test_ar1_validation_noise_is_independent_ar05`, `test_make_six_runs_does_not_crash`, `test_missing_and_categorical_variants_exercise_indicators`) or asserting static `pyproject.toml`/license text.

### Naming pattern across the suite

The 568 rename flags reflect a widespread project style of writing full-sentence assertion descriptions as test names (median flagged length: **60 chars**, range **50–82 chars**, plus 2 shorter names with filler phrases like `does_not_crash` and `has_the_expected`). All 568 suggested renames were verified to be valid, shorter Python identifiers with zero intra-file collisions.

### Zero-issue files (8)

- [test_code_history.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_code_history.py) (3)
- [test_distribution.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_distribution.py) (1)
- [test_hrf_options.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_options.py) (4)
- [test_hrf_reml_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_design.py) (3)
- [test_hrf_reml_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_properties.py) (3)
- [test_hrf_reml_ridge.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_ridge.py) (2)
- [test_reml_oracle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_oracle.py) (3)
- [test_reml_statistics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_statistics.py) (7)

---

## All 132 Performative Tests (57 Files)

### [test_ar1.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py) (`tests/test_ar1.py`, 3/48)

- [`test_default_rho_range_excludes_strong_negative_autocorrelation`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py#L284) — **performative:** Asserts hardcoded RHO_RANGE constant and repeats default clipping from test_pooled_is_clipped_median (rename → `test_default_rho_range_bounds`)
- [`test_a_bend_inside_the_default_rho_range_still_identifies_nothing`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py#L309) — **performative:** Duplicates interior-bend NaN rejection in test_a_bend_inside_the_pooling_range_identifies_nothing and test_a_bend_below_the_rho_range_does_not_block_inversion (rename → `test_bend_inside_default_range_returns_nan`)
- [`test_decreasing_identifiable_curve_is_inverted`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py#L494) — **performative:** Duplicates decreasing monotone curve inversion already covered by test_inversion_of_a_monotone_curve_is_plain_interpolation (name ok)

### [test_bids_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_bids_provenance.py) (`tests/test_bids_provenance.py`, 1/13)

- [`test_bids_projection_uses_the_shared_relative_path_rule`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_bids_provenance.py#L374) — **performative:** Asserts internal import identity and private symbol absence; path validation is in test_projection_rejects_invalid_options (rename → `test_bids_projection_shares_path_validator`)

### [test_data.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_data.py) (`tests/test_data.py`, 1/14)

- [`test_from_arrays_keeps_path_like_provenance_metadata`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_data.py#L163) — **performative:** Repeats path-like metadata check from test_annotation_and_activity_keys_may_look_like_paths via from_arrays (name ok)

### [test_dataclass_equality.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_dataclass_equality.py) (`tests/test_dataclass_equality.py`, 1/2)

- [`test_equal_content_compares_by_identity_without_raising`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_dataclass_equality.py#L59) — **performative:** Restates dataclass(eq=False) identity equality already checked by test_array_holding_dataclasses_do_not_generate_field_equality (rename → `test_array_dataclasses_compare_by_identity`)

### [test_denoising.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py) (`tests/test_denoising.py`, 10/46)

- [`test_selection_requires_analysis_data`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L176) — **performative:** Verifies a single isinstance type guard clause on the data argument (name ok)
- [`test_selection_has_no_mask_parameter`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L188) — **performative:** Inspects function signature for an absent parameter and tests Python's unknown-kwarg TypeError (name ok)
- [`test_default_selection_settings_follow_glmsingle`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L196) — **performative:** Inspects hardcoded signature parameter defaults without executing select_denoising (name ok)
- [`test_integer_fixed_threshold_is_stored_as_float`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L439) — **performative:** Checks trivial int-to-float coercion on one attribute with no downstream context (name ok)
- [`test_result_does_not_alias_caller_inputs`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L509) — **performative:** Only checks that converting counts to a tuple avoids aliasing a caller list (name ok)
- [`test_augmentation_requires_a_result_and_data`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L739) — **performative:** Verifies two simple isinstance type guard clauses on with_denoising arguments (name ok)
- [`test_augmented_data_supports_reselection_of_hrfs`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L801) — **performative:** Smoke check asserting only output shape; select_hrfs on augmented data runs in test_denoising_validation.py (name ok)
- [`test_denoising_assembly_accepts_finished_provenance`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L888) — **performative:** Exercises private _assemble helper to confirm it keeps passed provenance without adding caller coverage (name ok)
- [`test_selection_settings_and_pool_stage_are_named_records`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L972) — **performative:** Tests private stage record types and trivial attribute pass-through instead of caller behavior (rename → `test_selection_stage_records`)
- [`test_result_stores_each_fact_once`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py#L1030) — **performative:** Inspects private dataclass field layout and delegating properties instead of public behavior (name ok)

### [test_denoising_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py) (`tests/test_denoising_cv.py`, 4/30)

- [`test_missing_and_categorical_variants_exercise_indicators`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py#L332) — **performative:** Only sanity-checks local test fixture helpers and TaskModel attributes without exercising denoising CV (rename → `test_variants_include_missing_indicators`)
- [`test_scoring_features_are_the_task_features`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py#L376) — **performative:** Duplicates setup.scored/scoring checks in test_target_denominator_and_scored_features_are_fixed_across_counts and fixture group check in test_denoising_pool.py (name ok)
- [`test_coefficients_change_with_count_so_the_comparison_is_live`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py#L403) — **performative:** Fixture liveness check; any bug ignoring PC count is caught by test_scores_match_stacked_oracle (rename → `test_coefficients_vary_with_count`)
- [`test_selection_rejects_invalid_pcstop`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py#L493) — **performative:** Repeats invalid pcstop rejection from test_pcstop_must_be_finite_and_at_least_one via select_component_count (name ok)

### [test_denoising_gate.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py) (`tests/test_denoising_gate.py`, 6/34)

- [`test_gate_settings_are_validated`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L206) — **performative:** Checks trivial pass-through return values; valid gate settings are already exercised by every apply_gate test (name ok)
- [`test_gate_noise_models_are_accepted`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L235) — **performative:** Checks trivial identity return; valid noise models are already exercised by test_f_statistics_match_the_stacked_oracle (name ok)
- [`test_rho_is_estimated_separately_for_each_run`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L320) — **performative:** Subsumed by exact per-run ar_coefficients equality in test_f_statistics_match_the_stacked_oracle on the same input (name ok)
- [`test_ols_gate_records_no_coefficients`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L345) — **performative:** Repeats noise_model and all-NaN ar_coefficients checks from test_f_statistics_match_the_stacked_oracle on the same input (name ok)
- [`test_gate_defaults_are_declared_in_the_signature`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L762) — **performative:** Inspects hardcoded signature defaults already verified behaviorally by test_result_records_pcstop_and_gated_counts and test_provenance_records_the_gate (name ok)
- [`test_select_denoising_validates_gate_settings`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py#L785) — **performative:** Repeats validator rejections from test_gate_alphas_must_be_finite_and_strictly_between_zero_and_one, test_significance_gate_must_be_a_bool, and test_unknown_gate_noise_models_are_rejected via select_denoising (name ok)

### [test_denoising_pool.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py) (`tests/test_denoising_pool.py`, 3/39)

- [`test_onoff_r2_is_nan_for_zero_residual_energy`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py#L122) — **performative:** Subsumed by elementwise NaN and finite checks on the same statistic in test_onoff_r2_matches_the_stacked_oracle (name ok)
- [`test_onoff_r2_uses_every_run_with_its_own_nuisance`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py#L169) — **performative:** Repeats test_onoff_r2_matches_the_stacked_oracle on a 3-run subset of the same fixture without testing a distinct regime (name ok)
- [`test_every_feature_is_a_candidate_without_any_mask_parameter`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py#L229) — **performative:** Inspects parameter names and repeats mask partitioning already checked in test_pool_is_below_and_scoring_above_the_threshold (rename → `test_pool_masks_includes_all_features`)

### [test_denoising_validation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py) (`tests/test_denoising_validation.py`, 4/12)

- [`test_selection_never_sees_the_outer_run`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py#L82) — **performative:** Only checks fixture training run count and component row lengths already covered in test_denoising.py (name ok)
- [`test_ar1_validation_noise_is_independent_ar05`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py#L211) — **performative:** Tests only the synthetic test fixture generator without exercising any production code (name ok)
- [`test_glmsingle_attribution_ships_and_is_cited`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py#L263) — **performative:** Asserts static text and license citations in docs and docstrings without testing runtime behavior (name ok)
- [`test_package_is_mit_with_glmsingle_data_notice_only`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py#L284) — **performative:** Asserts static license metadata in pyproject.toml, LICENSE, and README without testing code behavior (name ok)

### [test_design_cache.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_cache.py) (`tests/test_design_cache.py`, 1/4)

- [`test_default_cache_holds_thirty_two_designs`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_cache.py#L18) — **performative:** Asserts a hardcoded private constant value with no behavioral context (name ok)

### [test_event_scaling.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_event_scaling.py) (`tests/test_event_scaling.py`, 1/21)

- [`test_task_model_defaults_to_time_on_task_and_records_it`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_event_scaling.py#L49) — **performative:** Duplicates TaskModel default dict check in test_default_task_model_is_task_only plus trivial attribute assertions (rename → `test_task_model_default_event_scaling`)

### [test_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit.py) (`tests/test_fit.py`, 1/27)

- [`test_standard_glm_operation_can_run_without_public_dispatch`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit.py#L861) — **performative:** Tests internal _standard_glm entry point duplicating fit and task_delta_r2 (test_task_delta_r2_compares_complete_and_nuisance_models) (rename → `test_standard_glm_direct_invocation`)

### [test_fit_diagnostics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_diagnostics.py) (`tests/test_fit_diagnostics.py`, 1/6)

- [`test_delta_activity_schema_is_shared`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_diagnostics.py#L41) — **performative:** Asserts internal dict keys already verified end-to-end by test_task_delta_r2_records_parent_model_and_diagnostics (name ok)

### [test_fit_lifecycle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_lifecycle.py) (`tests/test_fit_lifecycle.py`, 1/11)

- [`test_provenance_construction_failure_logs_failure`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_lifecycle.py#L114) — **performative:** Repeats extend_provenance failure check tested via the same monkeypatch in test_lifecycle.py::test_late_failure_logs_failed_and_never_completed (name ok)

### [test_fractional_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_cv.py) (`tests/test_fractional_cv.py`, 1/6)

- [`test_inner_validation_data_does_not_change_hrf_or_training_transform`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_cv.py#L153) — **performative:** Repeats inner-fold leakage checks via score_fraction_candidates; covered by test_inner_validation_cannot_train_hrf_or_encoding (rename → `test_fraction_cv_inner_validation_isolation`)

### [test_hrf_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py) (`tests/test_hrf_design.py`, 3/18)

- [`test_candidate_kernels_are_peak_normalized_through_hrf_kernel`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py#L180) — **performative:** Repeats candidate peak check from test_every_candidate_kernel_peaks_at_one via hrf_kernel wrapper and asserts __name__ (rename → `test_candidate_hrf_kernel_peak_normalization`)
- [`test_trial_regressors_match_nilearn_with_the_peak_kernel`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py#L189) — **performative:** Duplicates test_batched_trial_convolution_matches_nilearn_across_library with fewer candidates, simpler timing, and looser tolerance (rename → `test_trial_regressors_match_nilearn`)
- [`test_stimulus_regressor_scales_each_event_to_unit_peak`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py#L317) — **performative:** Repeats per-event unit-peak scaling already verified in test_custom_convolution_matches_independent_sampled_boxcars and test_single_event_responses_peak_at_one (rename → `test_stimulus_regressor_unit_peak_events`)

### [test_hrf_glm.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_glm.py) (`tests/test_hrf_glm.py`, 2/25)

- [`test_selected_glm_setting_mismatch_names_the_required_values`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_glm.py#L512) — **performative:** Duplicates test_selected_glm_rejects_mismatched_selection_settings on same inputs only to check error message values (rename → `test_selected_glm_mismatch_error_values`)
- [`test_selected_delta_analysis_id_hashes_shared_identity`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_glm.py#L722) — **performative:** Recomputes internal delta_r2_identity and analysis_fingerprint formula directly instead of testing provenance behavior (name ok)

### [test_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_library.py) (`tests/test_hrf_library.py`, 2/14)

- [`test_canonical_kernel_is_peak_scaled_nilearn_spm`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_library.py#L25) — **performative:** Repeats the canonical SPM kernel comparison already asserted in test_expanded_library_includes_legacy_anchor (name ok)
- [`test_two_level_library_has_no_informative_parameters`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_library.py#L203) — **performative:** Repeats the two-level exclusion rule already verified in test_informative_parameters_need_three_levels_and_nonzero_width (name ok)

### [test_hrf_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_selection.py) (`tests/test_hrf_reml_selection.py`, 1/11)

- [`test_cv_default_is_unchanged`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_selection.py#L49) — **performative:** Asserts default method='cv' equals explicit method='cv'; default change is already caught by test_reml_can_select_from_one_run (name ok)

### [test_hrf_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_selection.py) (`tests/test_hrf_selection.py`, 2/25)

- [`test_select_hrfs_is_the_only_name`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_selection.py#L568) — **performative:** Only checks a retired alias is absent via hasattr and ignores its fixture (name ok)
- [`test_selection_calculation_needs_no_logging_operation`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_selection.py#L620) — **performative:** Compares private helper _selection_values against its own wrapper select_hrfs and asserts internal dict keys (rename → `test_selection_values_without_logging`)

### [test_hrf_timing.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_timing.py) (`tests/test_hrf_timing.py`, 1/13)

- [`test_default_timing_bounds_cover_the_requested_ranges`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_timing.py#L173) — **performative:** Asserts the hardcoded TIMING_BOUNDS constant equals a literal copy of itself (rename → `test_default_timing_bounds`)

### [test_identity_names.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_identity_names.py) (`tests/test_identity_names.py`, 1/4)

- [`test_log_events_use_the_same_two_names`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_identity_names.py#L77) — **performative:** Repeats log fingerprint key checks already covered by test_lifecycle.py::test_completion_log_and_provenance_share_operation_identity and test_no_retired_identity_name_remains_in_the_package (name ok)

### [test_mixture_threshold.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mixture_threshold.py) (`tests/test_mixture_threshold.py`, 1/19)

- [`test_threshold_shifts_with_a_common_shift_of_both_modes`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mixture_threshold.py#L143) — **performative:** Duplicates shift equivariance from test_mixture_threshold_is_affine_equivariant_and_permutation_invariant and means/sds from test_threshold_matches_an_independent_mixture_fit (rename → `test_threshold_shift_equivariance`)

### [test_model.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_model.py) (`tests/test_model.py`, 2/11)

- [`test_noise_model_message_has_no_phase_reference`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_model.py#L70) — **performative:** Repeats noise_model validation from test_model_spec_rejects_invalid_arguments only to check error wording (name ok)
- [`test_prepared_shares_the_run_count_validator_with_data`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_model.py#L152) — **performative:** Checks internal function-identity sharing between modules rather than caller-visible behavior (name ok)

### [test_multirun.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_multirun.py) (`tests/test_multirun.py`, 1/11)

- [`test_fit_warns_for_rank_deficient_design`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_multirun.py#L172) — **performative:** Duplicates rank-deficiency warning check in test_fit_records_rank_deficiency_warning_in_provenance on identical input (name ok)

### [test_numerics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py) (`tests/test_numerics.py`, 6/20)

- [`test_basis_is_orthonormal_and_spans_the_design`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L23) — **performative:** Duplicates test_basis_is_orthonormal_with_the_rank_of_the_span and test_basis_contains_every_column_of_the_design in test_numerics_properties.py (name ok)
- [`test_basis_drops_redundant_columns`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L31) — **performative:** Duplicates test_a_column_inside_the_span_leaves_the_span_unchanged in test_numerics_properties.py on a single design (name ok)
- [`test_basis_of_no_columns_is_empty`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L38) — **performative:** Tests empty-column guard clause already covered by test_a_design_without_nonzero_columns_has_an_empty_basis in test_numerics_properties.py (name ok)
- [`test_residuals_are_orthogonal_to_the_basis`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L64) — **performative:** Duplicates test_residuals_are_orthogonal_to_the_basis_and_not_longer in test_numerics_properties.py on a single design (name ok)
- [`test_project_out_returns_the_residual`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L109) — **performative:** Duplicates test_project_out_agrees_with_residualise_and_orders_its_floors in test_numerics_properties.py on a single design (name ok)
- [`test_small_residual_on_a_large_nuisance_is_above_the_floors`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py#L211) — **performative:** Duplicates test_residual_eleven_decades_below_the_span_component_is_resolved in test_numerics_properties.py at lower nuisance scale (rename → `test_small_residual_survives_large_nuisance`)

### [test_package_build.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_package_build.py) (`tests/test_package_build.py`, 1/4)

- [`test_build_backend_is_uv_build`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_package_build.py#L27) — **performative:** Asserts hardcoded build-backend constants from pyproject.toml rather than testing build behavior (name ok)

### [test_prepared.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared.py) (`tests/test_prepared.py`, 1/13)

- [`test_prepared_normalization_activity_records_the_software_environment`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared.py#L531) — **performative:** Duplicates software_environment assertion in test_prepared_design_normalization_records_lifecycle_and_provenance (rename → `test_prepared_normalization_records_software`)

### [test_prepared_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py) (`tests/test_prepared_fit.py`, 3/29)

- [`test_task_delta_r2_prepared_rejects_materially_negative_nested_ols_difference`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py#L852) — **performative:** Mocks fit_r2_designs to repeat monotonicity check in test_nested_ols_delta_returns_r2_pair_and_rejects_nonmonotone (rename → `test_task_delta_r2_prepared_rejects_negative_delta`)
- [`test_task_delta_r2_prepared_takes_the_model_only_from_the_parent`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py#L1069) — **performative:** Restates Python TypeError for nonexistent keyword arguments on task_delta_r2_prepared (rename → `test_task_delta_r2_prepared_rejects_model_kwargs`)
- [`test_task_delta_r2_prepared_requires_a_fit_prepared_parent`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py#L1078) — **performative:** Duplicates non-fit_prepared parent rejection in test_task_delta_r2_prepared_logs_preidentity_failure_without_analysis_fingerprint (rename → `test_task_delta_r2_prepared_requires_parent`)

### [test_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py) (`tests/test_provenance.py`, 3/26)

- [`test_run_sources_requires_exactly_one_signal_and_events_source`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py#L128) — **performative:** Checks trivial attribute copy and default None; role validation is in test_run_sources_rejects_invalid_sources (rename → `test_run_sources_default_confounds`)
- [`test_source_without_sha256_serializes_without_the_key`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py#L395) — **performative:** Repeats absent-sha256 serialization check already covered in test_serialized_record_excludes_environment_paths_and_absent_digests (rename → `test_source_omits_absent_sha256`)
- [`test_frozen_sequences_are_plain_tuples`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py#L432) — **performative:** Repeats list-to-tuple freezing check from test_source_ref_owns_immutable_annotations with a trivial type assertion (name ok)

### [test_publication.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication.py) (`tests/test_publication.py`, 1/30)

- [`test_publication_accepts_destination_under_symlinked_tmp`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication.py#L184) — **performative:** Duplicates test_publication_accepts_destination_under_symlinked_ancestor using platform-dependent /tmp symlink (rename → `test_destination_under_symlinked_tmp`)

### [test_regularizers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py) (`tests/test_regularizers.py`, 7/8)

- [`test_the_two_families_differ_only_in_their_declared_fields`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L26) — **performative:** Asserts hardcoded attributes on internal strategy constants without exercising behavior (rename → `test_regularizer_family_fields`)
- [`test_families_are_found_by_name`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L41) — **performative:** Tests a two-entry internal dict lookup and unknown-key guard without caller context (name ok)
- [`test_grids_are_validated_and_ordered_from_least_to_most_shrinkage`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L48) — **performative:** Repeats grid sorting and validation covered by test_invalid_grid_rejected and test_invalid_fraction_grids_fail (rename → `test_regularizer_grid_validation_and_order`)
- [`test_the_shared_scorer_takes_the_family_instead_of_a_flag`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L61) — **performative:** Compares public scorer wrappers to the internal function they wrap; covered by CV oracle tests (rename → `test_shared_scorer_matches_public_scorers`)
- [`test_both_selections_name_their_chosen_penalty`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L79) — **performative:** Checks a trivial .penalty attribute alias with no polymorphic consumer context (name ok)
- [`test_no_function_threads_a_fractional_flag`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L100) — **performative:** AST style check on internal parameter names rather than runtime behavior (name ok)
- [`test_each_family_states_its_tie_rule_once`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py#L123) — **performative:** Greps source text for duplicated literals and checks constant prefixes instead of behavior (name ok)

### [test_reml.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py) (`tests/test_reml.py`, 3/23)

- [`test_all_features_dead_is_no_residual_signal`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py#L155) — **performative:** Duplicates test_no_residual_signal_has_no_estimated_variance_ratio on all-dead inputs with weaker assertions (name ok)
- [`test_no_groups_raises`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py#L208) — **performative:** Verifies a trivial empty-list guard clause with no error message check (name ok)
- [`test_no_restricted_dof_raises`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py#L276) — **performative:** Repeats test_reml_terms.py::test_no_restricted_dof_raises on the same full-rank case via fit_reml (name ok)

### [test_reml_adversarial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py) (`tests/test_reml_adversarial.py`, 3/24)

- [`test_narrow_minimum_is_selectable`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py#L57) — **performative:** Repeats narrow-minimum recovery from test_optimum_is_no_worse_than_known_positive_ratio via select_random_effects_design (name ok)
- [`test_selection_is_invariant_to_resolvable_fixed_span_shifts`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py#L278) — **performative:** Repeats fixed-span shift invariance from test_fit_is_invariant_to_resolvable_fixed_span_shifts via select_random_effects_design (rename → `test_selection_invariant_to_fixed_span_shifts`)
- [`test_tiny_unit_fixed_column_still_costs_a_degree_of_freedom`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py#L387) — **performative:** Subsumed by test_fit_does_not_depend_on_fixed_column_units, which checks restricted_dof across a wider 1e-20 to 1e15 scale spread (rename → `test_tiny_fixed_column_uses_dof`)

### [test_reml_search.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_search.py) (`tests/test_reml_search.py`, 2/24)

- [`test_identifiable_optimum_is_not_flagged`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_search.py#L377) — **performative:** Trivial negative check on ordinary input already covered by test_improvement_within_rounding_noise_does_not_beat_zero (name ok)
- [`test_upper_edge_is_a_case_of_unrefined`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_search.py#L412) — **performative:** Repeats test_reml.py::test_unrefined_flag_covers_the_upper_edge_and_is_read_only on identical input via minimize_ratio (name ok)

### [test_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_selection.py) (`tests/test_reml_selection.py`, 1/18)

- [`test_untruncated_selection_has_no_flag`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_selection.py#L335) — **performative:** Repeats the False-flag check on ordinary features in test_selection_reports_features_with_a_truncated_candidate (name ok)

### [test_removed_shims.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py) (`tests/test_removed_shims.py`, 2/2)

- [`test_retired_name_is_not_defined`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py#L28) — **performative:** Asserts deleted legacy symbols stay absent via hasattr without testing live behavior (name ok)
- [`test_the_deprecation_module_is_gone`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py#L33) — **performative:** Asserts a deleted private module fails to import without testing live behavior (name ok)

### [test_result_schemas.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_result_schemas.py) (`tests/test_result_schemas.py`, 1/9)

- [`test_shared_trial_design_owns_its_input_table`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_result_schemas.py#L77) — **performative:** Repeats SharedTrialDesign ownership check already parametrized in test_result_classes_own_their_arrays (name ok)

### [test_ridge_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_cv.py) (`tests/test_ridge_cv.py`, 2/9)

- [`test_validation_targets_use_candidate_penalty`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_cv.py#L149) — **performative:** Weaker check of candidate validation targets already verified by test_cv_matches_independent_augmented_ols_and_encoding (name ok)
- [`test_fold_record_takes_predictor_means_from_the_fold_design`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_cv.py#L161) — **performative:** Monkeypatches EncodingDesign.score to check which internal object supplies identical predictor_means (rename → `test_fold_provenance_predictor_means`)

### [test_selected_hrf_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_selected_hrf_fit.py) (`tests/test_selected_hrf_fit.py`, 2/10)

- [`test_fit_run_returns_a_named_group_run_fit`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_selected_hrf_fit.py#L282) — **performative:** Pins private _fit_run return type and dataclass field list rather than caller-facing behavior (name ok)
- [`test_selected_trial_operation_takes_keywords_only`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_selected_hrf_fit.py#L309) — **performative:** Inspects private function signature via reflection for keyword-only parameters without running behavior (name ok)

### [test_shared_assembly.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_shared_assembly.py) (`tests/test_shared_assembly.py`, 2/4)

- [`test_run_fits_carry_implied_alphas_as_a_field`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_shared_assembly.py#L33) — **performative:** Checks simple attribute copy from diagnostics and None default on private run-fit helpers (name ok)
- [`test_neither_single_trial_path_keeps_its_own_assembler`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_shared_assembly.py#L82) — **performative:** Checks absent private helper names via hasattr without executing any behavior (name ok)

### [test_single_trial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py) (`tests/test_single_trial.py`, 4/20)

- [`test_fit_single_trials_names_its_hrf_hrf_model`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py#L415) — **performative:** Checks Python TypeError on retired hrf kwarg and discards fit_single_trials result (name ok)
- [`test_fit_selected_hrfs_names_its_input_hrf_selection`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py#L424) — **performative:** Restates Python TypeError for missing or retired kwargs and discards valid call result (name ok)
- [`test_omitted_hrf_still_uses_canonical_default`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py#L436) — **performative:** Checks trivial default hrf_model=spm; canonical default verified by test_betas_and_pooled_r2_match_independent_augmented_ols (name ok)
- [`test_trial_operations_can_run_without_public_wrappers`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py#L444) — **performative:** Compares private functions against their own thin public wrappers; tautological against solver bugs (name ok)

### [test_single_trial_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial_design.py) (`tests/test_single_trial_design.py`, 1/10)

- [`test_rt_and_image_identity_have_no_design_effect`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial_design.py#L55) — **performative:** Repeats RT/stimulus-ID invariance via compile_trial_run; covered end-to-end by test_rt_and_stimulus_ids_never_change_fit (name ok)

### [test_sobol_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_sobol_hrf_library.py) (`tests/test_sobol_hrf_library.py`, 1/11)

- [`test_expanded_library_records_its_grid`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_sobol_hrf_library.py#L105) — **performative:** Asserts a single hardcoded origin dict constant with no surrounding behavioral context (name ok)

### [test_task_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_design.py) (`tests/test_task_design.py`, 1/18)

- [`test_modulator_has_no_center_option`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_design.py#L78) — **performative:** Checks TypeError for a nonexistent kwarg and duplicates Modulator.to_dict from test_task_model (name ok)

### [test_task_detection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py) (`tests/test_task_detection.py`, 3/18)

- [`test_detection_keeps_binary_trial_type_written_as_text`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py#L96) — **performative:** Duplicates string trial_type detection and empty-note checks in test_string_and_mixed_dtype_trial_types_become_one_level_set (name ok)
- [`test_notes_are_only_for_automatic_detection`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py#L103) — **performative:** Uses multilevel trial_type that never emits notes anyway, leaving explicit-modulator suppression untested (name ok)
- [`test_rt_duration_model_adds_the_duration_regressor`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py#L146) — **performative:** Repeats ConsDurRTDur from test_rt_model_names_choose_how_response_time_enters to check regressor_names already covered in test_event_scaling (name ok)

### [test_trial_encoding.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding.py) (`tests/test_trial_encoding.py`, 1/22)

- [`test_trial_predictors_follow_the_task_model`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding.py#L421) — **performative:** Repeats column selection check already asserted in test_trial_predictors_emit_indicator_columns_with_missing_as_nan (name ok)

### [test_cli.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py) (`tests/workflow/test_cli.py`, 7/36)

- [`test_categorical_modulator_flag_round_trips`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L203) — **performative:** Duplicates test_report_command_line_round_trips_through_the_parser and test_modulator_text_inverts_parse_modulator for categorical modulator round-tripping (name ok)
- [`test_settings_stay_strict_about_stage_requirements`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L226) — **performative:** Duplicates test_invalid_settings_name_the_field in test_settings.py without exercising the CLI (name ok)
- [`test_dry_run_with_string_trial_type_expands_indicators`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L251) — **performative:** Duplicates test_string_trial_type_is_expanded_into_indicators in test_run.py via the CLI dry-run entry point (rename → `test_dry_run_string_trial_type_indicators`)
- [`test_malformed_confounds_exit_two`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L297) — **performative:** Duplicates test_loading_errors_become_input_errors in test_run.py and test_input_problem_in_any_session_stops_before_fitting via CLI (name ok)
- [`test_missing_surface_mesh_exits_two`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L345) — **performative:** Duplicates test_missing_explicit_surface_mesh_stops_before_any_fitting in test_run.py via the CLI entry point (name ok)
- [`test_one_session_still_builds_its_settings`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L382) — **performative:** Single-session parsing is already covered by test_parser_builds_settings_with_defaults_and_overrides and single-session CLI runs (name ok)
- [`test_duration_modulator_flag_round_trips`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py#L528) — **performative:** Duplicates test_report_command_line_round_trips_through_the_parser and test_modulator_text_inverts_parse_modulator for duration modulator round-tripping (name ok)

### [test_inputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_inputs.py) (`tests/workflow/test_inputs.py`, 2/23)

- [`test_run_without_the_declared_levels_is_an_input_error`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_inputs.py#L89) — **performative:** Duplicates test_run_missing_a_level_is_an_input_error_naming_the_run by triggering the same missing-level InputError under automatic detection (rename → `test_run_missing_declared_levels_error`)
- [`test_automatic_trial_type_with_missing_values_is_an_input_error`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_inputs.py#L196) — **performative:** Superseded by test_auto_trial_type_with_missing_rows_names_run_count_and_remedy, which tests the same error plus count and remedy hints (rename → `test_auto_trial_type_missing_value_error`)

### [test_outputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py) (`tests/workflow/test_outputs.py`, 4/34)

- [`test_scalar_map_names_the_space_descriptor_and_statistic`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py#L70) — **performative:** Checks BIDS path formatting already verified by test_activation_exports_preserve_map_names_axis_and_values (rename → `test_scalar_map_path_format`)
- [`test_metadata_records_the_task_model_fingerprint`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py#L376) — **performative:** Checks a single attribute copy from task_model into metadata dict (name ok)
- [`test_metadata_records_time_on_task_hrf_normalization`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py#L382) — **performative:** Asserts a single hardcoded constant string in metadata with no varying behavior (name ok)
- [`test_hrf_boundary_table_is_the_pooled_summary_as_a_frame`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py#L736) — **performative:** Restates pd.DataFrame wrapper around hrf_boundary_summary plus a None guard clause (rename → `test_hrf_boundary_table_frame`)

### [test_package_layout.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_package_layout.py) (`tests/workflow/test_package_layout.py`, 1/2)

- [`test_workflow_package_is_importable`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_package_layout.py#L8) — **performative:** Only checks boldtailor.workflow imports, already verified by every workflow test file (name ok)

### [test_plots.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_plots.py) (`tests/workflow/test_plots.py`, 1/10)

- [`test_rt_check_figure_is_none_without_reaction_times`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_plots.py#L158) — **performative:** Verifies a trivial guard clause returning None when reaction times are absent (name ok)

### [test_records.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_records.py) (`tests/workflow/test_records.py`, 2/6)

- [`test_assembled_results_are_frozen_dataclasses`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_records.py#L44) — **performative:** Inspects frozen/eq dataclass decorator flags; immutability is already tested on instances (name ok)
- [`test_beta_model_reads_fractional_from_the_fit`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_records.py#L130) — **performative:** Checks trivial property forwarding already covered by test_fit_beta_models_yields_one_model_per_hrf_and_estimator (name ok)

### [test_report.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py) (`tests/workflow/test_report.py`, 3/13)

- [`test_embed_png_wraps_encoded_bytes_without_rendering`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py#L101) — **performative:** Tests a trivial base64 string wrapper already covered by test_report_has_a_section_per_stage_embedded_figures_and_a_manifest (name ok)
- [`test_command_line_quotes_paths_with_spaces`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py#L171) — **performative:** Duplicates space-quoting check already verified via shlex.split in test_command_line_reflects_non_default_settings (name ok)
- [`test_report_sections_can_render_from_explicit_inputs`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py#L238) — **performative:** Calls private _bodies to repeat glm/skipped/manifest assertions from test_report_has_a_section_per_stage_embedded_figures_and_a_manifest (rename → `test_report_explicit_inputs`)

### [test_run.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py) (`tests/workflow/test_run.py`, 3/25)

- [`test_glm_stage_requires_selected_hrfs`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py#L540) — **performative:** Only checks a None guard clause on private helper _fit_glms (name ok)
- [`test_summary_stage_requires_fitted_beta_models`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py#L546) — **performative:** Only checks an empty-dict guard clause on private helper _summarize_betas (name ok)
- [`test_glm_stage_returns_results_without_populating_session`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py#L552) — **performative:** Tests internal non-mutation of private _fit_glms rather than caller-visible workflow behavior (rename → `test_glm_stage_leaves_session_unchanged`)

### [test_settings.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_settings.py) (`tests/workflow/test_settings.py`, 2/23)

- [`test_explicit_paths_are_expanded_and_kept`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_settings.py#L60) — **performative:** Only checks attribute copy of an absolute output_dir without testing path expansion (name ok)
- [`test_rt_model_defaults_to_automatic_detection`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_settings.py#L318) — **performative:** Checks trivial default attribute and dataclass inequality; covered by test_rt_model_round_trips_and_feeds_task_detection and workflow runs (name ok)

### [test_synthetic_bids.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_synthetic_bids.py) (`tests/workflow/test_synthetic_bids.py`, 1/1)

- [`test_make_six_runs_does_not_crash`](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_synthetic_bids.py#L5) — **performative:** Only runs test fixture helper already exercised by six_run_dataset tests without asserting any behavior (rename → `test_make_six_runs_in_subprocess`)

---

## Per-File Summary (All 107 Files)

| File | Tests | Performative | Rename | Both | Clean |
| --- | ---: | ---: | ---: | ---: | ---: |
| [tests/test_ar1.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py) | 48 | 3 | 26 | 2 | 21 |
| [tests/test_arrays.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_arrays.py) | 5 | 0 | 1 | 0 | 4 |
| [tests/test_bids_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_bids_provenance.py) | 13 | 1 | 5 | 1 | 8 |
| [tests/test_choose_eligible.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_choose_eligible.py) | 7 | 0 | 5 | 0 | 2 |
| [tests/test_cifti.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_cifti.py) | 4 | 0 | 1 | 0 | 3 |
| [tests/test_code_history.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_code_history.py) | 3 | 0 | 0 | 0 | 3 |
| [tests/test_conventional_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_conventional_properties.py) | 3 | 0 | 3 | 0 | 0 |
| [tests/test_data.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_data.py) | 14 | 1 | 4 | 0 | 9 |
| [tests/test_dataclass_equality.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_dataclass_equality.py) | 2 | 1 | 2 | 1 | 0 |
| [tests/test_denoising.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py) | 46 | 10 | 20 | 1 | 17 |
| [tests/test_denoising_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py) | 30 | 4 | 10 | 2 | 18 |
| [tests/test_denoising_gate.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py) | 34 | 6 | 6 | 0 | 22 |
| [tests/test_denoising_pool.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py) | 39 | 3 | 16 | 1 | 21 |
| [tests/test_denoising_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_properties.py) | 2 | 0 | 2 | 0 | 0 |
| [tests/test_denoising_validation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py) | 12 | 4 | 4 | 0 | 4 |
| [tests/test_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design.py) | 13 | 0 | 7 | 0 | 6 |
| [tests/test_design_cache.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_cache.py) | 4 | 1 | 0 | 0 | 3 |
| [tests/test_design_inputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_inputs.py) | 4 | 0 | 1 | 0 | 3 |
| [tests/test_diagnostics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_diagnostics.py) | 14 | 0 | 9 | 0 | 5 |
| [tests/test_distribution.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_distribution.py) | 1 | 0 | 0 | 0 | 1 |
| [tests/test_encoding_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_encoding_design.py) | 4 | 0 | 4 | 0 | 0 |
| [tests/test_event_scaling.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_event_scaling.py) | 21 | 1 | 8 | 1 | 13 |
| [tests/test_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit.py) | 27 | 1 | 17 | 1 | 10 |
| [tests/test_fit_diagnostics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_diagnostics.py) | 6 | 1 | 5 | 0 | 0 |
| [tests/test_fit_lifecycle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_lifecycle.py) | 11 | 1 | 8 | 0 | 2 |
| [tests/test_fractional_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_cv.py) | 6 | 1 | 3 | 1 | 3 |
| [tests/test_fractional_ridge.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_ridge.py) | 11 | 0 | 5 | 0 | 6 |
| [tests/test_glmsingle_hrf.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_glmsingle_hrf.py) | 9 | 0 | 8 | 0 | 1 |
| [tests/test_hrf_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_cv.py) | 18 | 0 | 9 | 0 | 9 |
| [tests/test_hrf_cv_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_cv_properties.py) | 2 | 0 | 2 | 0 | 0 |
| [tests/test_hrf_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py) | 18 | 3 | 11 | 3 | 7 |
| [tests/test_hrf_glm.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_glm.py) | 25 | 2 | 10 | 1 | 14 |
| [tests/test_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_library.py) | 14 | 2 | 6 | 0 | 6 |
| [tests/test_hrf_options.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_options.py) | 4 | 0 | 0 | 0 | 4 |
| [tests/test_hrf_reml_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_design.py) | 3 | 0 | 0 | 0 | 3 |
| [tests/test_hrf_reml_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_properties.py) | 3 | 0 | 0 | 0 | 3 |
| [tests/test_hrf_reml_ridge.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_ridge.py) | 2 | 0 | 0 | 0 | 2 |
| [tests/test_hrf_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_selection.py) | 11 | 1 | 1 | 0 | 9 |
| [tests/test_hrf_reml_statistics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_statistics.py) | 3 | 0 | 2 | 0 | 1 |
| [tests/test_hrf_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_selection.py) | 25 | 2 | 11 | 1 | 13 |
| [tests/test_hrf_timing.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_timing.py) | 13 | 1 | 6 | 1 | 7 |
| [tests/test_identity_names.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_identity_names.py) | 4 | 1 | 0 | 0 | 3 |
| [tests/test_import_structure.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_import_structure.py) | 4 | 0 | 2 | 0 | 2 |
| [tests/test_lifecycle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_lifecycle.py) | 6 | 0 | 4 | 0 | 2 |
| [tests/test_logging.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_logging.py) | 7 | 0 | 4 | 0 | 3 |
| [tests/test_mixture_threshold.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mixture_threshold.py) | 19 | 1 | 6 | 1 | 13 |
| [tests/test_model.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_model.py) | 11 | 2 | 3 | 0 | 6 |
| [tests/test_multirun.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_multirun.py) | 11 | 1 | 4 | 0 | 6 |
| [tests/test_mutation_helpers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mutation_helpers.py) | 6 | 0 | 5 | 0 | 1 |
| [tests/test_notebook_workflow.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_notebook_workflow.py) | 8 | 0 | 3 | 0 | 5 |
| [tests/test_numerics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py) | 20 | 6 | 11 | 1 | 4 |
| [tests/test_numerics_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics_properties.py) | 27 | 0 | 15 | 0 | 12 |
| [tests/test_package_build.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_package_build.py) | 4 | 1 | 0 | 0 | 3 |
| [tests/test_parallel.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_parallel.py) | 3 | 0 | 1 | 0 | 2 |
| [tests/test_prepared.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared.py) | 13 | 1 | 10 | 1 | 3 |
| [tests/test_prepared_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py) | 29 | 3 | 22 | 3 | 7 |
| [tests/test_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py) | 26 | 3 | 10 | 2 | 15 |
| [tests/test_publication.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication.py) | 30 | 1 | 20 | 1 | 10 |
| [tests/test_publication_manifest.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication_manifest.py) | 11 | 0 | 5 | 0 | 6 |
| [tests/test_recovery.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_recovery.py) | 5 | 0 | 5 | 0 | 0 |
| [tests/test_regularizers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py) | 8 | 7 | 4 | 3 | 0 |
| [tests/test_reliability.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reliability.py) | 8 | 0 | 6 | 0 | 2 |
| [tests/test_reml.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py) | 23 | 3 | 3 | 0 | 17 |
| [tests/test_reml_adversarial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py) | 24 | 3 | 14 | 2 | 9 |
| [tests/test_reml_criterion.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_criterion.py) | 7 | 0 | 1 | 0 | 6 |
| [tests/test_reml_oracle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_oracle.py) | 3 | 0 | 0 | 0 | 3 |
| [tests/test_reml_plugin_calibration.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_plugin_calibration.py) | 6 | 0 | 6 | 0 | 0 |
| [tests/test_reml_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_properties.py) | 10 | 0 | 1 | 0 | 9 |
| [tests/test_reml_scientific_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_scientific_properties.py) | 7 | 0 | 6 | 0 | 1 |
| [tests/test_reml_scientific_regressions.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_scientific_regressions.py) | 5 | 0 | 3 | 0 | 2 |
| [tests/test_reml_search.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_search.py) | 24 | 2 | 3 | 0 | 19 |
| [tests/test_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_selection.py) | 18 | 1 | 5 | 0 | 12 |
| [tests/test_reml_statistics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_statistics.py) | 7 | 0 | 0 | 0 | 7 |
| [tests/test_reml_terms.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_terms.py) | 13 | 0 | 2 | 0 | 11 |
| [tests/test_removed_shims.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py) | 2 | 2 | 0 | 0 | 0 |
| [tests/test_result_schemas.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_result_schemas.py) | 9 | 1 | 2 | 0 | 6 |
| [tests/test_ridge_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_cv.py) | 9 | 2 | 3 | 1 | 5 |
| [tests/test_ridge_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_properties.py) | 2 | 0 | 2 | 0 | 0 |
| [tests/test_ridge_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_selection.py) | 12 | 0 | 1 | 0 | 11 |
| [tests/test_selected_hrf_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_selected_hrf_fit.py) | 10 | 2 | 5 | 0 | 3 |
| [tests/test_shared_assembly.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_shared_assembly.py) | 4 | 2 | 1 | 0 | 1 |
| [tests/test_single_trial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py) | 20 | 4 | 6 | 0 | 10 |
| [tests/test_single_trial_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial_design.py) | 10 | 1 | 0 | 0 | 9 |
| [tests/test_sobol_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_sobol_hrf_library.py) | 11 | 1 | 3 | 0 | 7 |
| [tests/test_software.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_software.py) | 4 | 0 | 2 | 0 | 2 |
| [tests/test_task_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_design.py) | 18 | 1 | 2 | 0 | 15 |
| [tests/test_task_detection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py) | 18 | 3 | 4 | 0 | 11 |
| [tests/test_task_model.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_model.py) | 20 | 0 | 4 | 0 | 16 |
| [tests/test_trial_encoding.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding.py) | 22 | 1 | 5 | 0 | 16 |
| [tests/test_trial_encoding_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding_properties.py) | 2 | 0 | 2 | 0 | 0 |
| [tests/test_within_run_cv_isolation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_within_run_cv_isolation.py) | 2 | 0 | 1 | 0 | 1 |
| [tests/workflow/test_analysis.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_analysis.py) | 6 | 0 | 5 | 0 | 1 |
| [tests/workflow/test_beta_series.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_beta_series.py) | 26 | 0 | 10 | 0 | 16 |
| [tests/workflow/test_cli.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py) | 36 | 7 | 11 | 1 | 19 |
| [tests/workflow/test_example_notebook.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_example_notebook.py) | 3 | 0 | 3 | 0 | 0 |
| [tests/workflow/test_files.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_files.py) | 13 | 0 | 5 | 0 | 8 |
| [tests/workflow/test_inputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_inputs.py) | 23 | 2 | 12 | 2 | 11 |
| [tests/workflow/test_outputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py) | 34 | 4 | 15 | 2 | 17 |
| [tests/workflow/test_package_layout.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_package_layout.py) | 2 | 1 | 1 | 0 | 0 |
| [tests/workflow/test_plots.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_plots.py) | 10 | 1 | 7 | 0 | 2 |
| [tests/workflow/test_records.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_records.py) | 6 | 2 | 2 | 0 | 2 |
| [tests/workflow/test_reml_workflow.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_reml_workflow.py) | 5 | 0 | 1 | 0 | 4 |
| [tests/workflow/test_report.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py) | 13 | 3 | 6 | 1 | 5 |
| [tests/workflow/test_run.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py) | 25 | 3 | 12 | 1 | 11 |
| [tests/workflow/test_settings.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_settings.py) | 23 | 2 | 5 | 0 | 16 |
| [tests/workflow/test_surfaces.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_surfaces.py) | 10 | 0 | 7 | 0 | 3 |
| [tests/workflow/test_synthetic_bids.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_synthetic_bids.py) | 1 | 1 | 1 | 1 | 0 |
| **Total** | **1,352** | **132** | **568** | **40** | **692** |
