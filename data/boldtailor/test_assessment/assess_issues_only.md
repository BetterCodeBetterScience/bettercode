# Flagged Tests Only (660 Issues Across 99 Files)

## [tests/test_ar1.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ar1.py) (27 flagged of 48: 3 performative, 26 rename)

```text
test_inversion_is_undefined_when_the_curve_turns_inside_the_pooling_range  real  rename → test_inversion_undefined_for_interior_turn
test_a_bend_beyond_the_pooling_range_leaves_the_curve_usable  real  rename → test_bend_beyond_pooling_range_inverts_branch
test_values_beyond_the_usable_branch_are_clipped_to_its_ends  real  rename → test_values_beyond_branch_clip_to_branch_ends
test_a_bend_inside_the_pooling_range_identifies_nothing  real  rename → test_bend_inside_pooling_range_returns_nan
test_a_flat_stretch_inside_the_pooling_range_identifies_nothing  real  rename → test_flat_curve_in_pooling_range_returns_nan
test_default_rho_range_excludes_strong_negative_autocorrelation  performative: Asserts hardcoded RHO_RANGE constant and repeats default clipping from test_pooled_is_clipped_median  rename → test_default_rho_range_bounds
test_a_bend_below_the_rho_range_does_not_block_inversion  real  rename → test_bend_below_rho_range_inverts_branch
test_a_bend_inside_the_default_rho_range_still_identifies_nothing  performative: Duplicates interior-bend NaN rejection in test_a_bend_inside_the_pooling_range_identifies_nothing and test_a_bend_below_the_rho_range_does_not_block_inversion  rename → test_bend_inside_default_range_returns_nan
test_values_below_the_range_are_clipped_to_the_branch_not_to_the_range  real  rename → test_values_below_rho_range_clip_to_branch
test_estimate_reports_whether_the_pooled_value_sits_on_a_bound  real  rename → test_estimate_reports_pooled_at_bound
test_pooled_value_at_the_upper_end_of_the_grid_is_reported_at_bound  real  rename → test_random_walk_saturates_upper_rho_bound
test_rho_range_reaches_both_the_inversion_and_the_pooling  real  rename → test_rho_range_governs_inversion_and_pooling
test_curve_bent_only_beyond_the_pooling_range_still_estimates_rho  real  rename → test_censored_design_recovers_rho
test_pooled_rho_is_not_pulled_to_the_far_end_by_a_bend_at_one_end  real  rename → test_saturated_design_avoids_tail_bend_bias
test_no_value_is_dropped_and_order_is_kept_whatever_the_tails  real  rename → test_inversion_preserves_order_despite_tails
test_values_on_the_pooling_branch_are_inverted_exactly  real  rename → test_inversion_exact_on_pooling_branch
test_inversion_of_a_monotone_curve_is_plain_interpolation  real  rename → test_monotone_inversion_matches_interp
test_uninformative_correction_curves_do_not_estimate_rho  real  rename → test_uninformative_curves_return_nan
test_decreasing_identifiable_curve_is_inverted  performative: Duplicates decreasing monotone curve inversion already covered by test_inversion_of_a_monotone_curve_is_plain_interpolation  name ok
test_nonadjacent_residual_coordinates_do_not_identify_rho  real  rename → test_nonadjacent_residuals_return_nan
test_estimator_moments_match_moment_polynomials_exactly  real  rename → test_lag_moments_match_polynomials
test_non_finite_signal_feature_gives_nan_not_error  real  rename → test_nonfinite_feature_returns_nan
test_lag_ratio_is_invariant_to_resolvable_design_span_shifts  real  rename → test_lag_ratio_invariant_to_span_shifts
test_lag_ratio_of_signals_inside_the_design_span_is_nan  real  rename → test_lag_ratio_in_design_span_is_nan
test_estimate_does_not_depend_on_reference_column_units  real  rename → test_estimate_invariant_to_column_units
test_lag_ratio_is_invariant_to_shifts_in_a_span_of_unequal_units  real  rename → test_lag_ratio_invariant_to_unequal_unit_shifts
test_ill_conditioned_saturated_span_signal_is_degenerate  real  rename → test_saturated_ill_conditioned_span_is_nan
```

## [tests/test_arrays.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_arrays.py) (1 flagged of 5: 0 performative, 1 rename)

```text
test_sum_arrays_preserves_sequential_rounding_and_ownership  real  rename → test_sum_arrays_sequential_order_and_ownership
```

## [tests/test_bids_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_bids_provenance.py) (5 flagged of 13: 1 performative, 5 rename)

```text
test_projection_matches_hand_authored_pinned_draft_fixture  real  rename → test_projection_matches_pinned_draft_fixture
test_logs_are_deterministic_newline_terminated_and_exclude_sensitive_runtime  real  rename → test_projected_logs_format_and_redaction
test_projection_equals_record_for_sensitive_looking_keys  real  rename → test_projection_keeps_sensitive_named_user_keys
test_bids_projection_uses_the_shared_relative_path_rule  performative: Asserts internal import identity and private symbol absence; path validation is in test_projection_rejects_invalid_options  rename → test_bids_projection_shares_path_validator
test_sidecar_paths_differing_only_in_case_are_both_projected  real  rename → test_sidecar_paths_preserve_case_distinction
```

## [tests/test_choose_eligible.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_choose_eligible.py) (5 flagged of 7: 0 performative, 5 rename)

```text
test_each_feature_takes_its_best_candidate_and_ties_keep_the_first  real  rename → test_best_candidate_and_tie_breaking
test_only_winners_and_the_canonical_candidate_are_checked  real  rename → test_only_winners_and_canonical_checked
test_an_ineligible_winner_is_excluded_everywhere_and_the_choice_repeats  real  rename → test_ineligible_winner_excluded_and_retried
test_a_scored_feature_left_without_a_candidate_is_an_error  real  rename → test_scored_feature_without_candidate_raises
test_unscored_candidates_are_checked_when_no_winner_is_eligible  real  rename → test_unscored_fallback_checks_until_eligible
```

## [tests/test_cifti.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_cifti.py) (1 flagged of 4: 0 performative, 1 rename)

```text
test_scalar_artifact_round_trips_names_axis_and_float32_values  real  rename → test_scalar_artifact_round_trip
```

## [tests/test_conventional_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_conventional_properties.py) (3 flagged of 3: 0 performative, 3 rename)

```text
test_extreme_column_scales_preserve_full_rank_and_estimability  real  rename → test_extreme_column_scales_stay_full_rank
test_conventional_fit_is_invariant_to_confound_and_task_column_scales  real  rename → test_conventional_fit_scale_invariance
test_conventional_fit_is_invariant_to_nuisance_transform_and_run_order  real  rename → test_conventional_fit_nuisance_order_invariance
```

## [tests/test_data.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_data.py) (5 flagged of 14: 1 performative, 4 rename)

```text
test_from_arrays_accepts_negative_onsets_without_trial_type  real  rename → test_from_arrays_negative_onsets_no_trial_type
test_from_arrays_keeps_path_like_provenance_metadata  performative: Repeats path-like metadata check from test_annotation_and_activity_keys_may_look_like_paths via from_arrays  name ok
test_from_arrays_accepts_run_wise_sources_and_stable_fingerprint  real  rename → test_from_arrays_run_sources_and_fingerprint
test_normalization_catches_final_failures_and_isolates_context  real  rename → test_normalization_failure_and_context_isolation
test_normalization_activity_records_the_software_environment  real  rename → test_normalization_records_software_environment
```

## [tests/test_dataclass_equality.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_dataclass_equality.py) (2 flagged of 2: 1 performative, 2 rename)

```text
test_array_holding_dataclasses_do_not_generate_field_equality  real  rename → test_array_dataclasses_disable_field_equality
test_equal_content_compares_by_identity_without_raising  performative: Restates dataclass(eq=False) identity equality already checked by test_array_holding_dataclasses_do_not_generate_field_equality  rename → test_array_dataclasses_compare_by_identity
```

## [tests/test_denoising.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising.py) (29 flagged of 46: 10 performative, 20 rename)

```text
test_selection_requires_analysis_data  performative: Verifies a single isinstance type guard clause on the data argument  name ok
test_selection_has_no_mask_parameter  performative: Inspects function signature for an absent parameter and tests Python's unknown-kwarg TypeError  name ok
test_default_selection_settings_follow_glmsingle  performative: Inspects hardcoded signature parameter defaults without executing select_denoising  name ok
test_count_and_tables_follow_the_cross_validated_choice  real  rename → test_count_and_tables_match_cv_choice
test_selection_finds_a_positive_count_on_the_fixture  real  rename → test_selection_finds_positive_count
test_final_pca_diagnostics_report_rank_and_singular_values  real  rename → test_final_pca_diagnostics
test_fold_diagnostics_record_runs_and_held_out_targets  real  rename → test_fold_diagnostics
test_custom_run_labels_name_runs_in_reasons_and_tables  real  rename → test_custom_run_labels
test_zero_count_augmentation_preserves_numerical_inputs  real  rename → test_zero_count_augmentation
test_final_pool_uses_the_mixture_threshold_of_onoff_r2  real  rename → test_final_pool_uses_mixture_threshold
test_integer_fixed_threshold_is_stored_as_float  performative: Checks trivial int-to-float coercion on one attribute with no downstream context  name ok
test_degenerate_mixture_raises_with_labels_and_a_hint  real  rename → test_degenerate_mixture_error_message
test_best_100_fallback_scores_the_top_features_and_is_recorded  real  rename → test_best_100_scoring_fallback
test_pcstop_one_never_chooses_fewer_than_the_best_count  real  rename → test_pcstop_one_picks_best_count
test_result_arrays_are_read_only_and_tables_are_copies  real  rename → test_result_arrays_and_tables_immutable
test_result_does_not_alias_caller_inputs  performative: Only checks that converting counts to a tuple avoids aliasing a caller list  name ok
test_selection_provenance_records_the_identity_of_every_choice  real  rename → test_selection_provenance_identity
test_augmentation_extends_provenance_and_annotates_sources  real  rename → test_augmentation_provenance_and_sources
test_augmentation_appends_named_components_and_keeps_everything_else  real  rename → test_augmentation_appends_components
test_augmentation_requires_a_result_and_data  performative: Verifies two simple isinstance type guard clauses on with_denoising arguments  name ok
test_fit_on_augmented_data_matches_explicitly_appended_pcs  real  rename → test_augmented_fit_matches_manual_pcs
test_augmented_data_supports_reselection_of_hrfs  performative: Smoke check asserting only output shape; select_hrfs on augmented data runs in test_denoising_validation.py  name ok
test_augmentation_without_confounds_annotates_the_signal_source  real  rename → test_augmentation_without_confounds
test_distinct_augmentations_of_sourced_data_have_distinct_analysis_ids  real  rename → test_distinct_augmentations_get_distinct_ids
test_denoising_assembly_accepts_finished_provenance  performative: Exercises private _assemble helper to confirm it keeps passed provenance without adding caller coverage  name ok
test_array_digest_hashes_shape_and_little_endian_float64_values  real  rename → test_array_digest_canonical_format
test_selection_settings_and_pool_stage_are_named_records  performative: Tests private stage record types and trivial attribute pass-through instead of caller behavior  rename → test_selection_stage_records
test_gate_settings_are_validated_when_selection_settings_are_built  real  rename → test_invalid_gate_settings_rejected
test_result_stores_each_fact_once  performative: Inspects private dataclass field layout and delegating properties instead of public behavior  name ok
```

## [tests/test_denoising_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_cv.py) (12 flagged of 30: 4 performative, 10 rename)

```text
test_counts_are_sorted_deduplicated_integers_including_zero  real  rename → test_validate_counts_sorts_and_deduplicates
test_choice_requires_a_scored_zero_count_and_aligned_scores  real  rename → test_choose_count_validates_inputs
test_missing_and_categorical_variants_exercise_indicators  performative: Only sanity-checks local test fixture helpers and TaskModel attributes without exercising denoising CV  rename → test_variants_include_missing_indicators
test_scoring_features_are_the_task_features  performative: Duplicates setup.scored/scoring checks in test_target_denominator_and_scored_features_are_fixed_across_counts and fixture group check in test_denoising_pool.py  name ok
test_target_denominator_and_scored_features_are_fixed_across_counts  real  rename → test_target_denominator_fixed_across_counts
test_coefficients_change_with_count_so_the_comparison_is_live  performative: Fixture liveness check; any bug ignoring PC count is caught by test_scores_match_stacked_oracle  rename → test_coefficients_vary_with_count
test_component_count_selection_uses_median_pooled_r2_and_pcstop  real  rename → test_select_component_count_matches_oracle
test_selection_rejects_invalid_pcstop  performative: Repeats invalid pcstop rejection from test_pcstop_must_be_finite_and_at_least_one via select_component_count  name ok
test_zero_energy_targets_are_excluded_for_every_fold_and_count  real  rename → test_zero_energy_targets_excluded
test_count_without_positive_residual_df_is_unavailable_in_training_folds  real  rename → test_count_exhausting_residual_df_unavailable
test_task_aligned_pcs_cannot_gain_by_removing_target_variance  real  rename → test_task_aligned_pcs_cannot_inflate_score
test_invalid_design_for_a_frozen_hrf_raises_naming_the_run  real  rename → test_invalid_frozen_hrf_design_names_run
```

## [tests/test_denoising_gate.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_gate.py) (12 flagged of 34: 6 performative, 6 rename)

```text
test_gate_settings_are_validated  performative: Checks trivial pass-through return values; valid gate settings are already exercised by every apply_gate test  name ok
test_gate_alphas_must_be_finite_and_strictly_between_zero_and_one  real  rename → test_invalid_gate_alphas_rejected
test_gate_noise_models_are_accepted  performative: Checks trivial identity return; valid noise models are already exercised by test_f_statistics_match_the_stacked_oracle  name ok
test_rho_is_estimated_separately_for_each_run  performative: Subsumed by exact per-run ar_coefficients equality in test_f_statistics_match_the_stacked_oracle on the same input  name ok
test_ols_gate_records_no_coefficients  performative: Repeats noise_model and all-NaN ar_coefficients checks from test_f_statistics_match_the_stacked_oracle on the same input  name ok
test_gate_alpha_settings_change_the_test_as_specified  real  rename → test_custom_gate_alphas_control_decision
test_ar1_gate_controls_false_positives_under_independent_ar1_noise  real  rename → test_ar1_gate_rejects_independent_ar1_noise
test_pcs_inside_the_indicator_span_leave_nothing_to_test  real  rename → test_indicator_span_pcs_exclude_all_features
test_internal_errors_in_the_fit_are_not_hidden_as_exclusions  real  rename → test_internal_fit_errors_propagate
test_gate_arrays_are_read_only_and_the_result_is_frozen  real  rename → test_gate_result_is_immutable
test_gate_defaults_are_declared_in_the_signature  performative: Inspects hardcoded signature defaults already verified behaviorally by test_result_records_pcstop_and_gated_counts and test_provenance_records_the_gate  name ok
test_select_denoising_validates_gate_settings  performative: Repeats validator rejections from test_gate_alphas_must_be_finite_and_strictly_between_zero_and_one, test_significance_gate_must_be_a_bool, and test_unknown_gate_noise_models_are_rejected via select_denoising  name ok
```

## [tests/test_denoising_pool.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_pool.py) (18 flagged of 39: 3 performative, 16 rename)

```text
test_onoff_r2_is_nan_for_zero_residual_energy  performative: Subsumed by elementwise NaN and finite checks on the same statistic in test_onoff_r2_matches_the_stacked_oracle  name ok
test_onoff_r2_ignores_modulators_and_uses_canonical_hrf  real  rename → test_onoff_r2_ignores_modulators_and_library
test_onoff_r2_uses_every_run_with_its_own_nuisance  performative: Repeats test_onoff_r2_matches_the_stacked_oracle on a 3-run subset of the same fixture without testing a distinct regime  name ok
test_every_feature_is_a_candidate_without_any_mask_parameter  performative: Inspects parameter names and repeats mask partitioning already checked in test_pool_is_below_and_scoring_above_the_threshold  rename → test_pool_masks_includes_all_features
test_statistic_must_be_a_real_vector_in_feature_order  real  rename → test_invalid_statistic_rejected
test_masks_must_be_disjoint_unless_the_fallback_was_used  real  rename → test_pool_masks_disjoint_invariant
test_auto_threshold_is_the_mixture_threshold_of_all_finite_values  real  rename → test_auto_threshold_uses_all_finite_values
test_auto_threshold_warns_when_the_mixture_fit_did_not_converge  real  rename → test_auto_threshold_warns_on_nonconvergence
test_auto_threshold_on_the_fixture_pools_the_noise_features  real  rename → test_auto_threshold_separates_fixture_groups
test_degenerate_auto_threshold_names_the_context_and_suggests_a_fixed_one  real  rename → test_degenerate_auto_threshold_error_message
test_fallback_scores_the_100_highest_defined_features  real  rename → test_fallback_selects_top_100_defined
test_fallback_with_fewer_candidates_scores_all_of_them  real  rename → test_fallback_with_fewer_than_100_candidates
test_rank_two_oracle_span_orthonormal_and_nuisance_orthogonal  real  rename → test_run_components_matches_rank_two_oracle
test_singular_values_are_those_of_the_normalized_projected_pool  real  rename → test_singular_values_and_vectors_match_svd
test_duplicate_nuisance_columns_do_not_create_components  real  rename → test_collinear_nuisance_invariance
test_all_pool_columns_in_nuisance_span_give_rank_zero  real  rename → test_nuisance_only_pool_gives_rank_zero
test_prefix_returns_leading_components_and_rejects_unavailable  real  rename → test_prefix_slicing_and_validation
test_analysis_components_are_per_run_and_recover_latent  real  rename → test_analysis_components_recover_latent
```

## [tests/test_denoising_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_properties.py) (2 flagged of 2: 0 performative, 2 rename)

```text
test_run_components_is_invariant_to_signal_scale_and_nuisance_transform  real  rename → test_run_components_transform_invariance
test_choose_count_respects_zero_baseline_and_pcstop_one_argmax  real  rename → test_choose_count_baseline_and_argmax
```

## [tests/test_denoising_validation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_denoising_validation.py) (8 flagged of 12: 4 performative, 4 rename)

```text
test_selection_never_sees_the_outer_run  performative: Only checks fixture training run count and component row lengths already covered in test_denoising.py  name ok
test_frozen_training_estimates_better_predict_the_outer_task_signal  real  rename → test_frozen_estimates_predict_outer_signal
test_frozen_pool_and_count_improve_outer_run_beta_recovery  real  rename → test_frozen_pool_improves_outer_betas
test_without_shared_noise_the_default_library_also_chooses_zero  real  rename → test_no_shared_noise_default_library
test_independent_autocorrelated_noise_chooses_zero_components  real  rename → test_independent_ar1_noise_chooses_zero
test_ar1_validation_noise_is_independent_ar05  performative: Tests only the synthetic test fixture generator without exercising any production code  name ok
test_glmsingle_attribution_ships_and_is_cited  performative: Asserts static text and license citations in docs and docstrings without testing runtime behavior  name ok
test_package_is_mit_with_glmsingle_data_notice_only  performative: Asserts static license metadata in pyproject.toml, LICENSE, and README without testing code behavior  name ok
```

## [tests/test_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design.py) (7 flagged of 13: 0 performative, 7 rename)

```text
test_compile_nuisance_designs_excludes_events_and_retains_nuisance  real  rename → test_compile_nuisance_designs_columns
test_compile_nuisance_designs_matches_nilearn_without_events  real  rename → test_compile_nuisance_designs_matches_nilearn
test_compile_designs_warns_and_records_early_event_exclusion  real  rename → test_compile_designs_early_event_exclusion
test_compile_designs_contextualizes_invalid_nilearn_options  real  rename → test_compile_designs_invalid_nilearn_options
test_compile_designs_with_task_model_uses_nilearn_task_columns_and_nuisance  real  rename → test_compile_designs_with_task_model
test_compile_designs_with_task_model_reports_data_errors_with_run  real  rename → test_compile_designs_task_model_error_context
test_plain_string_hrf_keeps_confound_names_ending_in_kernel  real  rename → test_string_hrf_preserves_kernel_confound_name
```

## [tests/test_design_cache.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_cache.py) (1 flagged of 4: 1 performative, 0 rename)

```text
test_default_cache_holds_thirty_two_designs  performative: Asserts a hardcoded private constant value with no behavioral context  name ok
```

## [tests/test_design_inputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_design_inputs.py) (1 flagged of 4: 0 performative, 1 rename)

```text
test_onset_errors_name_the_subject_supplied_by_the_caller  real  rename → test_onset_errors_include_subject
```

## [tests/test_diagnostics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_diagnostics.py) (9 flagged of 14: 0 performative, 9 rename)

```text
test_trial_weighted_t_test_matches_scipy_and_preserves_inputs  real  rename → test_one_sample_t_matches_scipy
test_missing_values_and_degenerate_columns_are_explicit  real  rename → test_one_sample_t_missing_and_degenerate
test_matched_feature_masks_exclude_only_invalid_rt_or_beta  real  rename → test_correlate_rt_masks_invalid_values
test_even_run_points_are_even_only_and_centered_with_matching_mask  real  rename → test_even_run_points_centers_masked_even_runs
test_mismatched_trials_and_ambiguous_run_numbers_fail  real  rename → test_correlate_rt_rejects_invalid_inputs
test_pearson_correlation_needs_three_observations_and_variance  real  rename → test_pearson_correlation_bounds_and_min_n
test_pooled_rt_correlation_requires_at_least_two_residual_df  real  rename → test_pooled_rt_correlation_min_residual_df
test_one_sample_t_is_invariant_to_positive_scaling_and_run_regrouping  real  rename → test_one_sample_t_scale_and_split_invariance
test_correlate_rt_is_invariant_to_run_shifts_and_positive_scaling  real  rename → test_correlate_rt_shift_and_scale_invariance
```

## [tests/test_encoding_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_encoding_design.py) (4 flagged of 4: 0 performative, 4 rename)

```text
test_scoring_a_prepared_design_matches_the_one_step_evaluation  real  rename → test_prepared_design_matches_one_step_eval
test_a_design_holds_only_predictor_statistics_and_is_frozen  real  rename → test_encoding_design_reusable_and_immutable
test_preparation_rejects_what_the_one_step_evaluation_rejects  real  rename → test_encoding_design_validation_stages
test_ridge_cv_prepares_one_design_and_one_table_copy_per_fold  real  rename → test_ridge_cv_prepares_design_once_per_fold
```

## [tests/test_event_scaling.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_event_scaling.py) (8 flagged of 21: 1 performative, 8 rename)

```text
test_task_model_defaults_to_time_on_task_and_records_it  performative: Duplicates TaskModel default dict check in test_default_task_model_is_task_only plus trivial attribute assertions  rename → test_task_model_default_event_scaling
test_time_on_task_columns_scale_every_event_by_one_reference_constant  real  rename → test_time_on_task_column_scaling
test_fixed_duration_columns_match_peak_scaling_up_to_grid_discretization  real  rename → test_fixed_duration_matches_peak_scaling
test_duration_modulator_column_is_unit_height_rt_boxcars  real  rename → test_duration_modulator_rt_boxcars
test_duration_modulator_missing_values_follow_the_policy  real  rename → test_duration_modulator_missing_policy
test_selection_recovers_hrf_from_matched_time_on_task_rt_durations  real  rename → test_selection_recovers_hrf_time_on_task
test_selection_without_reference_rejects_varying_durations  real  rename → test_select_hrfs_rejects_varying_durations
test_duration_modulator_with_missing_values_builds_columns_quietly  real  rename → test_duration_modulator_missing_compiles
```

## [tests/test_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit.py) (17 flagged of 27: 1 performative, 17 rename)

```text
test_fit_accepts_zero_sst_features_without_inference_warnings  real  rename → test_fit_zero_sst_features_no_warnings
test_feature_constant_in_one_run_has_undefined_contrasts  real  rename → test_feature_constant_in_one_run
test_fit_rejects_run_without_positive_residual_degrees_of_freedom  real  rename → test_fit_rejects_zero_residual_dof
test_fit_owns_designs_and_exposes_immutable_provenance  real  rename → test_fit_owns_designs_and_provenance
test_fit_extends_input_provenance_and_exposes_result_provenance  real  rename → test_fit_extends_input_provenance
test_fit_analysis_fingerprint_depends_on_data_and_model  real  rename → test_fit_analysis_fingerprint_sensitivity
test_fit_marks_local_callable_hrf_as_partially_reproducible  real  rename → test_fit_local_callable_hrf_provenance
test_task_delta_r2_compares_complete_and_nuisance_models  real  rename → test_task_delta_r2_full_vs_nuisance
test_make_task_delta_r2_result_rejects_overflow_without_warning  real  rename → test_make_task_delta_r2_result_rejects_overflow
test_make_task_delta_r2_result_rejects_nonfinite_or_nonnumeric_nuisance_designs  real  rename → test_make_task_delta_r2_result_rejects_bad_designs
test_task_delta_r2_rejects_full_result_for_changed_model  real  rename → test_task_delta_r2_rejects_changed_model
test_task_delta_r2_rejects_full_result_for_changed_data  real  rename → test_task_delta_r2_rejects_changed_data
test_task_delta_r2_succeeds_with_anonymous_in_memory_data  real  rename → test_task_delta_r2_allows_anonymous_data
test_task_delta_r2_records_parent_model_and_diagnostics  real  rename → test_task_delta_r2_records_provenance
test_canonical_selection_and_plain_spm_fit_agree_in_scale  real  rename → test_canonical_selection_matches_plain_spm
test_nilearn_basis_fit_records_nilearn_sum_normalization  real  rename → test_nilearn_basis_records_sum_normalization
test_standard_glm_operation_can_run_without_public_dispatch  performative: Tests internal _standard_glm entry point duplicating fit and task_delta_r2 (test_task_delta_r2_compares_complete_and_nuisance_models)  rename → test_standard_glm_direct_invocation
```

## [tests/test_fit_diagnostics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_diagnostics.py) (6 flagged of 6: 1 performative, 5 rename)

```text
test_nested_ols_tolerance_keeps_roundoff_but_rejects_material_loss  real  rename → test_nested_ols_tolerance_boundary
test_contrast_metadata_preserves_expression_weights_and_ownership  real  rename → test_contrast_metadata_ownership
test_nested_ols_delta_returns_r2_pair_and_rejects_nonmonotone  real  rename → test_nested_ols_delta_monotonicity
test_delta_activity_schema_is_shared  performative: Asserts internal dict keys already verified end-to-end by test_task_delta_r2_records_parent_model_and_diagnostics  name ok
test_delta_result_constructor_rejects_impossible_negative_delta  real  rename → test_delta_result_rejects_negative_delta
test_delta_identity_is_activity_minus_run_specific_keys  real  rename → test_delta_identity_matches_activity
```

## [tests/test_fit_lifecycle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fit_lifecycle.py) (9 flagged of 11: 1 performative, 8 rename)

```text
test_normal_exit_logs_completion_without_building_provenance  real  rename → test_normal_exit_logs_without_provenance
test_provenance_builder_does_not_mutate_operation_or_log  real  rename → test_provenance_builder_no_mutation_or_log
test_provenance_construction_failure_logs_failure  performative: Repeats extend_provenance failure check tested via the same monkeypatch in test_lifecycle.py::test_late_failure_logs_failed_and_never_completed  name ok
test_builder_can_run_after_scope_without_inheriting_unrelated_context  real  rename → test_builder_after_scope_ignores_outer_context
test_nested_operations_restore_context_and_bound_history  real  rename → test_nested_operations_context_and_event_bound
test_finish_fit_identifies_the_operation_by_its_activity  real  rename → test_finish_fit_sets_fingerprint_and_software
test_normalization_logs_the_same_completion_event_it_records  real  rename → test_normalization_shares_completion_event
test_normalization_failure_logs_failed_with_the_known_data_fingerprint  real  rename → test_normalization_failure_keeps_data_fingerprint
test_latest_activity_is_an_owned_copy_of_the_last_activity  real  rename → test_latest_activity_returns_owned_copy
```

## [tests/test_fractional_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_cv.py) (3 flagged of 6: 1 performative, 3 rename)

```text
test_selector_chooses_different_fractions_and_preserves_undefined_locations  real  rename → test_fraction_selector_choices_and_masks
test_inner_validation_data_does_not_change_hrf_or_training_transform  performative: repeats inner-fold leakage checks via score_fraction_candidates; covered by test_inner_validation_cannot_train_hrf_or_encoding  rename → test_fraction_cv_inner_validation_isolation
test_prepared_fraction_run_betas_match_oracle_in_any_order  real  rename → test_prepared_fraction_run_betas_any_order
```

## [tests/test_fractional_ridge.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_fractional_ridge.py) (5 flagged of 11: 0 performative, 5 rename)

```text
test_fraction_mapping_preserves_target_scaling_and_unpenalized_confounds  real  rename → test_fraction_fit_scaling_and_confounds
test_fraction_solver_handles_ill_conditioning_and_undefined_features  real  rename → test_fraction_solver_ill_conditioned_and_nan
test_public_fraction_fits_keep_trial_units_and_hrf_groups  real  rename → test_public_fraction_fits_match_oracle
test_fraction_results_own_arrays_without_solver_mutation  real  rename → test_fraction_results_copy_input_arrays
test_fraction_alphas_returns_zero_for_zero_ols_column  real  rename → test_fraction_alphas_zero_ols_column
```

## [tests/test_glmsingle_hrf.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_glmsingle_hrf.py) (8 flagged of 9: 0 performative, 8 rename)

```text
test_glmsingle_curves_are_the_published_library_at_unit_peak  real  rename → test_glmsingle_curves_shape_and_peaks
test_glmsingle_candidate_kernel_is_the_curve_resampled_to_the_design_grid  real  rename → test_glmsingle_kernel_resampling
test_glmsingle_candidate_requires_a_valid_library_index  real  rename → test_glmsingle_candidate_rejects_invalid_index
test_glmsingle_library_is_canonical_plus_twenty_empirical_kernels  real  rename → test_glmsingle_library_composition
test_timing_table_measures_empirical_kernels_and_leaves_gammas_blank  real  rename → test_timing_table_empirical_kernels
test_default_library_is_timing_samples_plus_glmsingle_plus_canonical  real  rename → test_default_library_composition
test_library_rebuilds_exactly_from_its_parameter_table  real  rename → test_library_from_table_roundtrip
test_default_library_is_shared_however_its_defaults_are_spelled  real  rename → test_default_library_cache_canonicalization
```

## [tests/test_hrf_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_cv.py) (9 flagged of 18: 0 performative, 9 rename)

```text
test_task_only_model_reproduces_mean_stimulus_statistics  real  rename → test_task_only_model_matches_mean_stimulus
test_noise_free_task_model_scores_one_only_with_the_full_model  real  rename → test_noise_free_full_model_scores_one
test_singular_pooled_training_matrix_marks_candidate_ineligible  real  rename → test_singular_pooled_gram_marks_ineligible
test_profiled_column_inside_nuisance_span_is_ineligible  real  rename → test_profiled_column_in_nuisance_is_ineligible
test_trial_matrix_has_one_column_per_event_whatever_the_task_model  real  rename → test_trial_matrix_columns_match_events
test_cache_key_includes_task_model_and_modulator_values  real  rename → test_cache_key_tracks_model_and_modulators
test_prediction_loss_tolerance_sums_absolute_regressor_cross_terms  real  rename → test_prediction_loss_cancellation_tolerance
test_cached_run_design_exposes_no_mutable_bookkeeping  real  rename → test_cached_run_design_has_no_mutable_attrs
test_trial_matrices_are_cached_per_design_and_released_with_it  real  rename → test_trial_matrix_cache_releases_with_design
```

## [tests/test_hrf_cv_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_cv_properties.py) (2 flagged of 2: 0 performative, 2 rename)

```text
test_loro_scores_are_invariant_to_signal_scale_and_run_order  real  rename → test_loro_scores_scale_and_order_invariance
test_choose_eligible_is_feature_permutation_equivariant  real  rename → test_choose_eligible_permutation_equivariance
```

## [tests/test_hrf_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_design.py) (11 flagged of 18: 3 performative, 11 rename)

```text
test_custom_convolution_matches_independent_sampled_boxcars  real  rename → test_custom_convolution_matches_boxcar_oracle
test_batched_trial_convolution_matches_nilearn_across_library  real  rename → test_batched_trial_convolution_matches_nilearn
test_string_models_resolve_to_peak_normalized_kernels  real  rename → test_string_hrf_models_peak_normalize
test_candidate_kernels_are_peak_normalized_through_hrf_kernel  performative: Repeats candidate peak check from test_every_candidate_kernel_peaks_at_one via hrf_kernel wrapper and asserts __name__  rename → test_candidate_hrf_kernel_peak_normalization
test_trial_regressors_match_nilearn_with_the_peak_kernel  performative: Duplicates test_batched_trial_convolution_matches_nilearn_across_library with fewer candidates, simpler timing, and looser tolerance  rename → test_trial_regressors_match_nilearn
test_single_trial_provenance_records_peak_normalization  real  rename → test_single_trial_provenance_normalization
test_boxcar_response_peak_matches_brute_force_convolution  real  rename → test_boxcar_response_peak_matches_convolution
test_scaled_realized_event_responses_peak_at_exactly_one  real  rename → test_scaled_event_responses_peak_at_one
test_short_trial_columns_follow_their_own_unit_peak_responses  real  rename → test_short_trial_columns_per_event_peak
test_stimulus_regressor_scales_each_event_to_unit_peak  performative: Repeats per-event unit-peak scaling already verified in test_custom_convolution_matches_independent_sampled_boxcars and test_single_event_responses_peak_at_one  rename → test_stimulus_regressor_unit_peak_events
test_cached_boxcar_sampling_is_read_only_and_shared_by_both_callers  real  rename → test_boxcar_sampling_cache_shared_and_readonly
```

## [tests/test_hrf_glm.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_glm.py) (11 flagged of 25: 2 performative, 10 rename)

```text
test_custom_hrf_keeps_condition_and_confound_names_distinct  real  rename → test_custom_hrf_avoids_confound_name_collision
test_selected_delta_succeeds_with_anonymous_run_sources  real  rename → test_selected_delta_anonymous_sources
test_selected_delta_handles_constant_target_after_hrf_transfer  real  rename → test_selected_delta_constant_transferred_target
test_selected_glm_group_designs_equal_scored_task_columns  real  rename → test_selected_glm_designs_match_task_columns
test_selected_glm_spm_group_also_uses_shared_task_columns  real  rename → test_selected_glm_spm_uses_task_columns
test_selected_glm_setting_mismatch_names_the_required_values  performative: Duplicates test_selected_glm_rejects_mismatched_selection_settings on same inputs only to check error message values  rename → test_selected_glm_mismatch_error_values
test_selected_glm_accepts_selection_on_a_subset_task_model  real  rename → test_selected_glm_accepts_subset_task_model
test_selected_glm_reports_design_errors_with_the_run_once  real  rename → test_selected_glm_design_error_run_prefix
test_task_model_selected_glm_matches_nilearn_on_known_amplitudes  real  rename → test_task_model_selected_glm_matches_nilearn
test_selected_delta_analysis_id_hashes_shared_identity  performative: Recomputes internal delta_r2_identity and analysis_fingerprint formula directly instead of testing provenance behavior  name ok
test_selected_glm_group_design_rejects_pairs_that_were_not_fitted  real  rename → test_selected_glm_rejects_unfitted_design_pairs
```

## [tests/test_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_library.py) (8 flagged of 14: 2 performative, 6 rename)

```text
test_canonical_kernel_is_peak_scaled_nilearn_spm  performative: Repeats the canonical SPM kernel comparison already asserted in test_expanded_library_includes_legacy_anchor  name ok
test_custom_kernel_matches_notebook_and_independent_density  real  rename → test_custom_kernel_matches_reference_density
test_parameter_order_is_stable_and_empty_grid_is_canonical  real  rename → test_parameter_order_and_empty_grid
test_direct_spm_candidate_cannot_mislabel_fixed_kernel  real  rename → test_spm_candidate_rejects_wrong_parameters
test_informative_parameters_need_three_levels_and_nonzero_width  real  rename → test_expanded_library_informative_parameters
test_two_level_library_has_no_informative_parameters  performative: Repeats the two-level exclusion rule already verified in test_informative_parameters_need_three_levels_and_nonzero_width  name ok
test_fingerprint_depends_on_parameters_rounded_to_six_significant_digits  real  rename → test_fingerprint_ignores_subrounding_noise
test_legacy_fingerprint_reproduces_the_curve_byte_hash  real  rename → test_legacy_fingerprint_matches_curve_hash
```

## [tests/test_hrf_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_selection.py) (2 flagged of 11: 1 performative, 1 rename)

```text
test_cv_default_is_unchanged  performative: Asserts default method='cv' equals explicit method='cv'; default change is already caught by test_reml_can_select_from_one_run  name ok
test_reml_split_keeps_winner_when_test_mean_is_unestimable  real  rename → test_reml_split_unestimable_test_mean
```

## [tests/test_hrf_reml_statistics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_reml_statistics.py) (2 flagged of 3: 0 performative, 2 rename)

```text
test_public_selection_matches_dense_restricted_likelihood  real  rename → test_public_selection_matches_dense_reml
test_reference_mean_misspecification_changes_apparent_trial_variance  real  rename → test_wrong_reference_mean_inflates_variance
```

## [tests/test_hrf_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_selection.py) (12 flagged of 25: 2 performative, 11 rename)

```text
test_noise_free_mean_response_and_rank_redundant_nuisance  real  rename → test_noise_free_recovery_with_redundant_nuisance
test_structurally_invalid_candidate_excluded_and_canonical_nan  real  rename → test_ineligible_canonical_excluded_and_nan
test_results_owned_metadata_independent_and_fingerprinted  real  rename → test_selection_results_ownership_and_fingerprints
test_select_hrf_with_task_model_matches_task_model_oracle  real  rename → test_select_hrfs_task_model_matches_oracle
test_task_model_changes_selection_identity_and_rt_now_matters  real  rename → test_task_model_changes_design_fingerprint
test_evaluate_split_with_task_model_returns_named_amplitude_rows  real  rename → test_evaluate_split_task_model_amplitudes
test_default_evaluation_amplitudes_are_one_row_named_task  real  rename → test_default_split_amplitude_shape_and_name
test_evaluation_result_rejects_mismatched_amplitude_rows  real  rename → test_evaluation_result_validates_amplitudes
test_selection_flags_each_parameter_edge_of_the_selected_kernel  real  rename → test_selection_parameter_bound_flags
test_sobol_pick_near_response_delay_low_edge_flags_only_that_edge  real  rename → test_sobol_near_edge_bound_flag
test_select_hrfs_is_the_only_name  performative: Only checks a retired alias is absent via hasattr and ignores its fixture  name ok
test_selection_calculation_needs_no_logging_operation  performative: Compares private helper _selection_values against its own wrapper select_hrfs and asserts internal dict keys  rename → test_selection_values_without_logging
```

## [tests/test_hrf_timing.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_hrf_timing.py) (6 flagged of 13: 1 performative, 6 rename)

```text
test_spm_and_timing_parameterizations_round_trip_exactly  real  rename → test_spm_and_timing_roundtrip
test_canonical_spm_has_the_expected_timing  real  rename → test_canonical_spm_timing
test_timing_sampler_hits_realized_bounds_and_records_rejections  real  rename → test_timing_sampler_bounds_and_rejections
test_timing_sampler_is_deterministic_and_rejects_bad_requests  real  rename → test_timing_sampler_determinism_and_validation
test_default_timing_bounds_cover_the_requested_ranges  performative: Asserts the hardcoded TIMING_BOUNDS constant equals a literal copy of itself  rename → test_default_timing_bounds
test_timing_sampler_keeps_drawing_when_most_of_the_box_is_infeasible  real  rename → test_timing_sampler_survives_high_rejection
```

## [tests/test_identity_names.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_identity_names.py) (1 flagged of 4: 1 performative, 0 rename)

```text
test_log_events_use_the_same_two_names  performative: Repeats log fingerprint key checks already covered by test_lifecycle.py::test_completion_log_and_provenance_share_operation_identity and test_no_retired_identity_name_remains_in_the_package  name ok
```

## [tests/test_import_structure.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_import_structure.py) (2 flagged of 4: 0 performative, 2 rename)

```text
test_no_module_imports_a_private_name_of_another_module  real  rename → test_no_cross_module_private_imports
test_package_imports_are_at_module_level_outside_the_cli  real  rename → test_no_lazy_imports_outside_cli
```

## [tests/test_lifecycle.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_lifecycle.py) (4 flagged of 6: 0 performative, 4 rename)

```text
test_success_logs_started_then_completed_with_one_execution_id  real  rename → test_success_logs_started_and_completed
test_completion_log_and_provenance_share_operation_identity  real  rename → test_completion_log_matches_provenance_identity
test_early_argument_failure_logs_failed_and_never_completed  real  rename → test_early_argument_failure_logs_failed
test_analysis_ids_do_not_depend_on_the_software_environment  real  rename → test_analysis_fingerprint_ignores_software_env
```

## [tests/test_logging.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_logging.py) (4 flagged of 7: 0 performative, 4 rename)

```text
test_bind_context_nests_optional_ids_and_resets_after_success  real  rename → test_bind_context_nesting_and_reset
test_from_arrays_logs_structured_records_without_mutating_loggers  real  rename → test_from_arrays_logs_without_mutating_loggers
test_from_arrays_logs_failure_and_resets_context_after_exception  real  rename → test_from_arrays_failure_logs_and_resets_context
test_explicit_none_clears_one_context_field_and_restores_parent  real  rename → test_explicit_none_clears_context_field
```

## [tests/test_mixture_threshold.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mixture_threshold.py) (6 flagged of 19: 1 performative, 6 rename)

```text
test_reported_parameters_put_the_tail_posterior_crossing_at_the_threshold  real  rename → test_posterior_crossing_at_threshold
test_threshold_shifts_with_a_common_shift_of_both_modes  performative: Duplicates shift equivariance from test_mixture_threshold_is_affine_equivariant_and_permutation_invariant and means/sds from test_threshold_matches_an_independent_mixture_fit  rename → test_threshold_shift_equivariance
test_unimodal_normal_completes_and_records_convergence  real  rename → test_unimodal_normal_convergence
test_heavy_tailed_unimodal_gives_a_stable_pool_fraction  real  rename → test_heavy_tailed_unimodal_stability
test_tail_posterior_never_at_or_below_one_half_raises  real  rename → test_no_posterior_crossing_raises
test_mixture_threshold_is_affine_equivariant_and_permutation_invariant  real  rename → test_mixture_threshold_affine_and_order
```

## [tests/test_model.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_model.py) (5 flagged of 11: 2 performative, 3 rename)

```text
test_noise_model_message_has_no_phase_reference  performative: Repeats noise_model validation from test_model_spec_rejects_invalid_arguments only to check error wording  name ok
test_model_identity_reports_selected_hrf_without_a_lazy_import  real  rename → test_model_identity_with_selected_hrf
test_model_identity_keeps_the_models_own_hrf_by_default  real  rename → test_model_identity_default_hrf
test_nuisance_model_settings_describe_the_nuisance_only_model  real  rename → test_nuisance_model_settings
test_prepared_shares_the_run_count_validator_with_data  performative: Checks internal function-identity sharing between modules rather than caller-visible behavior  name ok
```

## [tests/test_multirun.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_multirun.py) (5 flagged of 11: 1 performative, 4 rename)

```text
test_fit_allows_run_specific_designs_and_matches_first_level_model  real  rename → test_fit_run_specific_designs_match_nilearn
test_fit_ar1_r2_uses_original_signal_space_across_runs  real  rename → test_fit_ar1_multirun_r2_original_space
test_fit_warns_for_rank_deficient_design  performative: Duplicates rank-deficiency warning check in test_fit_records_rank_deficiency_warning_in_provenance on identical input  name ok
test_fit_records_run_diagnostics_without_serializing_design_values  real  rename → test_fit_multirun_diagnostics_privacy
test_duplicated_regressor_variance_and_stat_match_reduced_design  real  rename → test_duplicated_regressor_variance_and_stat
```

## [tests/test_mutation_helpers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_mutation_helpers.py) (5 flagged of 6: 0 performative, 5 rename)

```text
test_fit_buffers_write_updates_only_selected_feature_positions  real  rename → test_fit_buffers_write_selected_positions
test_selection_buffers_rank_only_supported_fits_and_keep_the_first_tie  real  rename → test_selection_buffers_ranking_and_tie_breaking
test_selection_gap_is_undefined_with_fewer_than_two_supported_fits  real  rename → test_selection_gap_nan_without_two_fits
test_censor_response_time_in_place_changes_only_invalid_times  real  rename → test_censor_response_time_invalid_values
test_field_mutators_replace_fields_without_aliasing_source_arrays  real  rename → test_field_mutators_copy_and_freeze_fields
```

## [tests/test_notebook_workflow.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_notebook_workflow.py) (3 flagged of 8: 0 performative, 3 rename)

```text
test_ignored_notebooks_export_only_inputs_and_require_staging  real  rename → test_sync_exports_notebook_inputs
test_notebook_edits_update_python_without_altering_staged_content  real  rename → test_notebook_edit_updates_python_unstaged
test_python_edit_updates_local_notebook_and_keeps_unaffected_outputs  real  rename → test_python_edit_syncs_to_notebook
```

## [tests/test_numerics.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics.py) (16 flagged of 20: 6 performative, 11 rename)

```text
test_basis_is_orthonormal_and_spans_the_design  performative: Duplicates test_basis_is_orthonormal_with_the_rank_of_the_span and test_basis_contains_every_column_of_the_design in test_numerics_properties.py  name ok
test_basis_drops_redundant_columns  performative: Duplicates test_a_column_inside_the_span_leaves_the_span_unchanged in test_numerics_properties.py on a single design  name ok
test_basis_of_no_columns_is_empty  performative: Tests empty-column guard clause already covered by test_a_design_without_nonzero_columns_has_an_empty_basis in test_numerics_properties.py  name ok
test_residuals_are_orthogonal_to_the_basis  performative: Duplicates test_residuals_are_orthogonal_to_the_basis_and_not_longer in test_numerics_properties.py on a single design  name ok
test_amplification_is_the_inverse_relative_singular_value_of_unit_columns  real  rename → test_amplification_matches_unit_column_svd
test_basis_and_amplification_do_not_depend_on_column_units  real  rename → test_conditioned_basis_ignores_column_units
test_only_exactly_zero_columns_are_dropped_for_their_norm  real  rename → test_only_zero_columns_are_dropped
test_orthogonal_columns_in_unequal_units_have_no_amplification  real  rename → test_orthogonal_columns_have_unit_amplification
test_project_out_returns_the_residual  performative: Duplicates test_project_out_agrees_with_residualise_and_orders_its_floors in test_numerics_properties.py on a single design  name ok
test_rounding_floor_covers_span_signals_of_unit_scaled_designs  real  rename → test_rounding_floor_covers_unit_scaled_span
test_uncertainty_floor_covers_span_signals_of_collinear_designs  real  rename → test_uncertainty_floor_covers_collinear_span
test_rounding_floor_alone_would_miss_collinear_residue  real  rename → test_collinear_residue_exceeds_rounding_floor
test_unit_noise_on_a_drift_design_is_far_above_both_floors  real  rename → test_drift_design_noise_above_floors
test_small_residual_on_a_large_nuisance_is_above_the_floors  performative: Duplicates test_residual_eleven_decades_below_the_span_component_is_resolved in test_numerics_properties.py at lower nuisance scale  rename → test_small_residual_survives_large_nuisance
test_exactly_removable_shift_in_unequal_units_is_above_the_floors  real  rename → test_removable_unequal_unit_shift_above_floors
test_project_out_does_not_overflow_uncertainty_floor_for_large_signals  real  rename → test_project_out_large_signal_no_overflow
```

## [tests/test_numerics_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_numerics_properties.py) (15 flagged of 27: 0 performative, 15 rename)

```text
test_rank_tolerance_scales_with_the_norm_and_ignores_orientation  real  rename → test_rank_tolerance_symmetry_and_scaling
test_amplification_starts_at_one_and_does_not_decrease  real  rename → test_amplification_monotonic_from_one
test_basis_rank_and_amplification_ignore_column_units  real  rename → test_basis_invariant_to_column_units
test_basis_span_and_amplification_ignore_column_order  real  rename → test_basis_invariant_to_column_order
test_a_column_inside_the_span_leaves_the_span_unchanged  real  rename → test_in_span_column_preserves_basis
test_a_design_without_nonzero_columns_has_an_empty_basis  real  rename → test_zero_design_returns_empty_basis
test_residuals_are_orthogonal_to_the_basis_and_not_longer  real  rename → test_residuals_orthogonal_and_contractive
test_residualising_twice_changes_nothing_beyond_rounding  real  rename → test_residualise_is_idempotent
test_project_out_agrees_with_residualise_and_orders_its_floors  real  rename → test_project_out_residual_and_floor_order
test_rounding_floor_is_a_fixed_fraction_of_the_signal_energy  real  rename → test_rounding_floor_proportional_to_energy
test_span_signals_of_well_conditioned_designs_are_below_rounding  real  rename → test_well_conditioned_span_below_rounding_floor
test_unit_residual_survives_a_span_shift_in_any_column_units  real  rename → test_unit_residual_survives_span_shift
test_a_basis_vector_raises_the_floor_by_its_own_amplification  real  rename → test_basis_vector_scales_uncertainty_floor
test_span_signals_along_a_weak_direction_stay_below_uncertainty  real  rename → test_weak_collinear_span_below_uncertainty
test_residual_eleven_decades_below_the_span_component_is_resolved  real  rename → test_tiny_residual_resolved_above_uncertainty
```

## [tests/test_package_build.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_package_build.py) (1 flagged of 4: 1 performative, 0 rename)

```text
test_build_backend_is_uv_build  performative: Asserts hardcoded build-backend constants from pyproject.toml rather than testing build behavior  name ok
```

## [tests/test_parallel.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_parallel.py) (1 flagged of 3: 0 performative, 1 rename)

```text
test_process_batches_are_bounded_ordered_and_thread_limited  real  rename → test_parallel_process_batches
```

## [tests/test_prepared.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared.py) (10 flagged of 13: 1 performative, 10 rename)

```text
test_prepared_analysis_owns_inputs_and_returns_defensive_state  real  rename → test_prepared_analysis_owns_inputs
test_prepared_analysis_accessors_return_defensive_copies  real  rename → test_prepared_analysis_defensive_accessors
test_prepared_analysis_accepts_path_like_names_and_metadata  real  rename → test_prepared_analysis_path_like_metadata
test_prepared_design_fingerprint_is_stable_and_value_sensitive  real  rename → test_prepared_design_fingerprint_stability
test_prepared_design_fingerprint_includes_structure_and_run_order  real  rename → test_prepared_design_fingerprint_structure
test_prepared_design_normalization_records_lifecycle_and_provenance  real  rename → test_prepared_normalization_lifecycle_provenance
test_prepared_design_provenance_retains_canonical_metadata_and_versions  real  rename → test_prepared_provenance_canonical_metadata
test_prepared_design_provenance_is_private_and_warns_for_anonymous_sources  real  rename → test_prepared_provenance_privacy_and_anonymous
test_normalization_catches_final_failures_and_isolates_context  real  rename → test_normalization_failure_context_isolation
test_prepared_normalization_activity_records_the_software_environment  performative: Duplicates software_environment assertion in test_prepared_design_normalization_records_lifecycle_and_provenance  rename → test_prepared_normalization_records_software
```

## [tests/test_prepared_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_prepared_fit.py) (22 flagged of 29: 3 performative, 22 rename)

```text
test_fit_prepared_combines_run_specific_designs_and_pools_r_squared  real  rename → test_fit_prepared_multirun_designs_and_r2
test_fit_prepared_rejects_nonpositive_residual_degrees_of_freedom  real  rename → test_fit_prepared_rejects_zero_residual_dof
test_fit_prepared_owns_results_and_reports_prepared_design_provenance  real  rename → test_fit_prepared_owns_results_and_provenance
test_fit_prepared_records_stable_analysis_identity_and_complete_activity  real  rename → test_fit_prepared_identity_and_activity
test_fit_prepared_analysis_fingerprint_tracks_all_fit_inputs  real  rename → test_fit_prepared_fingerprint_tracks_inputs
test_fit_prepared_leaves_analysis_identity_unavailable_for_anonymous_sources  real  rename → test_fit_prepared_anonymous_no_fingerprint
test_fit_prepared_preserves_privacy_in_failure_logs_and_provenance  real  rename → test_fit_prepared_log_and_provenance_privacy
test_fit_prepared_sanitizes_injected_traceback_and_object_repr  real  rename → test_fit_prepared_sanitizes_error_logs
test_task_delta_r2_prepared_uses_nested_ols_and_role_selected_designs  real  rename → test_task_delta_r2_prepared_role_nested_ols
test_task_delta_r2_prepared_returns_owned_readonly_arrays_and_copied_designs  real  rename → test_task_delta_r2_prepared_readonly_ownership
test_task_delta_r2_prepared_rejects_incomplete_role_partitions  real  rename → test_task_delta_r2_prepared_rejects_bad_roles
test_task_delta_r2_prepared_rejects_changed_parent_identity  real  rename → test_task_delta_r2_prepared_parent_mismatch
test_task_delta_r2_prepared_rejects_invalid_parent_dimensions  real  rename → test_task_delta_r2_prepared_rejects_bad_dims
test_task_delta_r2_prepared_requires_reliable_parent_identity  real  rename → test_task_delta_r2_prepared_requires_sources
test_task_delta_r2_prepared_rejects_materially_negative_nested_ols_difference  performative: Mocks fit_r2_designs to repeat monotonicity check in test_nested_ols_delta_returns_r2_pair_and_rejects_nonmonotone  rename → test_task_delta_r2_prepared_rejects_negative_delta
test_task_delta_r2_prepared_records_lifecycle_and_diagnostic_provenance  real  rename → test_task_delta_r2_prepared_lifecycle_provenance
test_task_delta_r2_prepared_logs_downstream_failure_with_comparison_fingerprint  real  rename → test_task_delta_r2_prepared_downstream_failure_log
test_task_delta_r2_prepared_logs_preidentity_failure_without_analysis_fingerprint  real  rename → test_task_delta_r2_prepared_preidentity_failure_log
test_task_delta_r2_prepared_reads_the_model_from_provenance  real  rename → test_task_delta_r2_prepared_provenance_model
test_task_delta_r2_prepared_restores_expression_contrasts  real  rename → test_task_delta_r2_prepared_expression_contrasts
test_task_delta_r2_prepared_takes_the_model_only_from_the_parent  performative: Restates Python TypeError for nonexistent keyword arguments on task_delta_r2_prepared  rename → test_task_delta_r2_prepared_rejects_model_kwargs
test_task_delta_r2_prepared_requires_a_fit_prepared_parent  performative: Duplicates non-fit_prepared parent rejection in test_task_delta_r2_prepared_logs_preidentity_failure_without_analysis_fingerprint  rename → test_task_delta_r2_prepared_requires_parent
```

## [tests/test_provenance.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_provenance.py) (11 flagged of 26: 3 performative, 10 rename)

```text
test_run_sources_requires_exactly_one_signal_and_events_source  performative: Checks trivial attribute copy and default None; role validation is in test_run_sources_rejects_invalid_sources  rename → test_run_sources_default_confounds
test_provenance_record_owns_nested_inputs_and_preserves_order  real  rename → test_provenance_record_owns_nested_inputs
test_provenance_record_round_trips_without_sharing_state  real  rename → test_provenance_record_round_trip_isolation
test_provenance_record_accepts_additive_version_one_fields  real  rename → test_provenance_record_preserves_extra_fields
test_canonical_json_and_metadata_fingerprint_are_stable_across_mapping_order  real  rename → test_canonical_json_and_fingerprint_key_order
test_incomplete_sources_clear_metadata_fingerprint_and_add_quality_warning  real  rename → test_incomplete_sources_clear_fingerprint_and_warn
test_serialized_record_excludes_environment_paths_and_absent_digests  real  rename → test_serialized_record_excludes_paths_and_digests
test_extension_preserves_fields_without_parent_serialization  real  rename → test_extend_provenance_no_parent_serialization
test_source_without_sha256_serializes_without_the_key  performative: Repeats absent-sha256 serialization check already covered in test_serialized_record_excludes_environment_paths_and_absent_digests  rename → test_source_omits_absent_sha256
test_record_round_trips_a_digest_key_in_extra_fields_without_rejection  real  rename → test_record_preserves_extra_digest_key
test_frozen_sequences_are_plain_tuples  performative: Repeats list-to-tuple freezing check from test_source_ref_owns_immutable_annotations with a trivial type assertion  name ok
```

## [tests/test_publication.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication.py) (20 flagged of 30: 1 performative, 20 rename)

```text
test_artifact_owns_payload_bytes_and_validates_relative_posix_path  real  rename → test_artifact_copies_mutable_payload
test_artifact_rejects_paths_that_are_not_relative_normalized_posix  real  rename → test_artifact_rejects_invalid_paths
test_preflight_rejects_invalid_requests_before_writing  real  rename → test_preflight_rejects_invalid_requests
test_publication_accepts_destination_under_symlinked_tmp  performative: Duplicates test_publication_accepts_destination_under_symlinked_ancestor using platform-dependent /tmp symlink  rename → test_destination_under_symlinked_tmp
test_publication_accepts_destination_under_symlinked_ancestor  real  rename → test_destination_under_symlinked_ancestor
test_publication_writes_real_files_and_returns_only_artifact_paths  real  rename → test_publish_writes_artifact_set
test_existing_collision_is_refused_before_any_artifact_is_replaced  real  rename → test_collision_refused_atomically
test_preflight_rejects_source_output_overlap_without_modifying_source  real  rename → test_rejects_source_output_overlap
test_failure_at_every_replace_boundary_restores_original_set  real  rename → test_rollback_at_every_replace_boundary
test_successful_overwrite_replaces_the_complete_set_and_cleans_debris  real  rename → test_overwrite_replaces_set_cleanly
test_failure_log_is_single_jsonl_stream_and_redacts_sensitive_context  real  rename → test_failure_log_redacts_context
test_source_files_are_read_only_inputs_on_success_and_failure  real  rename → test_read_only_sources_stay_untouched
test_lock_timeout_is_contextual_and_leaves_no_partial_artifact  real  rename → test_lock_timeout_reports_context
test_source_overlap_through_destination_parent_alias_is_rejected  real  rename → test_source_overlap_via_parent_alias
test_failed_restore_retains_original_and_reports_recovery  real  rename → test_failed_restore_reports_recovery
test_cleanup_failure_does_not_change_publication_outcome  real  rename → test_cleanup_failure_preserves_outcome
test_existing_transaction_is_never_removed_on_identifier_collision  real  rename → test_stage_id_collision_preserves_orphan
test_publication_failure_ledger_omits_exception_names_and_text  real  rename → test_failure_ledger_omits_exception_details
test_recovery_directory_names_a_directory_that_exists  real  rename → test_recovery_dir_falls_back_to_stage
test_control_sibling_shares_the_destination_prefix_and_is_identifiable  real  rename → test_is_control_directory_distinguishes_sibling
```

## [tests/test_publication_manifest.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_publication_manifest.py) (5 flagged of 11: 0 performative, 5 rename)

```text
test_removal_and_promotion_failures_restore_entire_previous_set  real  rename → test_manifest_failure_restores_previous_set
test_missing_or_legacy_manifest_does_not_infer_files_to_remove  real  rename → test_missing_or_legacy_manifest_skips_removal
test_manifest_cleanup_requires_an_overwritten_manifest_artifact  real  rename → test_manifest_cleanup_rejects_invalid_options
test_stale_manifest_entries_cannot_delete_protected_source_ancestors  real  rename → test_stale_manifest_protects_source_ancestors
test_invalid_relative_manifest_entries_are_never_deletion_targets  real  rename → test_invalid_manifest_entries_ignored
```

## [tests/test_recovery.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_recovery.py) (5 flagged of 5: 0 performative, 5 rename)

```text
test_fractional_cv_prefers_shrinkage_when_trials_overlap_and_noise_is_high  real  rename → test_fractional_cv_shrinks_under_high_noise
test_fractional_cv_selects_ols_when_noise_is_negligible  real  rename → test_fractional_cv_selects_ols_at_low_noise
test_shared_alpha_cv_prefers_a_positive_penalty_under_high_noise  real  rename → test_shared_alpha_cv_shrinks_under_high_noise
test_hrf_selection_recovers_the_generating_kernel_under_ar1_noise  real  rename → test_hrf_selection_recovers_kernels_under_ar1
test_hrf_selection_keeps_canonical_when_truth_is_canonical  real  rename → test_hrf_selection_keeps_canonical_truth
```

## [tests/test_regularizers.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_regularizers.py) (8 flagged of 8: 7 performative, 4 rename)

```text
test_the_two_families_differ_only_in_their_declared_fields  performative: asserts hardcoded attributes on internal strategy constants without exercising behavior  rename → test_regularizer_family_fields
test_families_are_found_by_name  performative: tests a two-entry internal dict lookup and unknown-key guard without caller context  name ok
test_grids_are_validated_and_ordered_from_least_to_most_shrinkage  performative: repeats grid sorting and validation covered by test_invalid_grid_rejected and test_invalid_fraction_grids_fail  rename → test_regularizer_grid_validation_and_order
test_the_shared_scorer_takes_the_family_instead_of_a_flag  performative: compares public scorer wrappers to the internal function they wrap; covered by CV oracle tests  rename → test_shared_scorer_matches_public_scorers
test_both_selections_name_their_chosen_penalty  performative: checks a trivial .penalty attribute alias with no polymorphic consumer context  name ok
test_no_function_threads_a_fractional_flag  performative: AST style check on internal parameter names rather than runtime behavior  name ok
test_prepared_fraction_betas_retain_no_signal_sized_arrays  real  rename → test_prepared_fraction_betas_drop_signal_arrays
test_each_family_states_its_tie_rule_once  performative: greps source text for duplicated literals and checks constant prefixes instead of behavior  name ok
```

## [tests/test_reliability.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reliability.py) (6 flagged of 8: 0 performative, 6 rename)

```text
test_curve_correlations_match_pearson_over_full_common_time_grid  real  rename → test_curve_correlations_match_pearson
test_invalid_selections_are_not_silently_reinterpreted  real  rename → test_curve_correlations_reject_invalid_ids
test_all_pairs_and_canonical_baselines_match_direct_curve_correlations  real  rename → test_compare_hrfs_matches_direct_correlations
test_parameter_variability_uses_values_not_categorical_ids  real  rename → test_parameter_sd_uses_parameter_values
test_library_indices_map_missing_selections_to_minus_one  real  rename → test_library_indices_normalizes_missing
test_finite_mean_ignores_nonfinite_values_and_keeps_empty_columns_nan  real  rename → test_finite_mean_ignores_nonfinite
```

## [tests/test_reml.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml.py) (6 flagged of 23: 3 performative, 3 rename)

```text
test_all_features_dead_is_no_residual_signal  performative: Duplicates test_no_residual_signal_has_no_estimated_variance_ratio on all-dead inputs with weaker assertions  name ok
test_no_groups_raises  performative: Verifies a trivial empty-list guard clause with no error message check  name ok
test_no_restricted_dof_raises  performative: Repeats test_reml_terms.py::test_no_restricted_dof_raises on the same full-rank case via fit_reml  name ok
test_unrefined_flag_covers_the_upper_edge_and_is_read_only  real  rename → test_fit_unrefined_flag
test_live_subset_computes_fixed_basis_once_when_mixing_dead_features  real  rename → test_mixed_dead_features_reuse_fixed_basis
test_no_residual_signal_has_no_estimated_variance_ratio  real  rename → test_no_residual_signal_returns_nan
```

## [tests/test_reml_adversarial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_adversarial.py) (15 flagged of 24: 3 performative, 14 rename)

```text
test_narrow_minimum_is_selectable  performative: Repeats narrow-minimum recovery from test_optimum_is_no_worse_than_known_positive_ratio via select_random_effects_design  name ok
test_confounding_after_fixed_projection_is_unidentifiable  real  rename → test_projected_confounding_is_unidentifiable
test_random_covariance_proportional_to_ar1_noise_is_unidentifiable  real  rename → test_ar1_proportional_covariance_unidentifiable
test_differing_scales_across_groups_identify_the_ratio  real  rename → test_differing_group_scales_identify_ratio
test_near_confounded_design_is_not_flagged_unidentifiable  real  rename → test_near_confounded_design_stays_identifiable
test_only_unidentifiable_candidates_leave_the_null_fit  real  rename → test_only_unidentifiable_candidates_keep_null
test_fit_is_invariant_to_resolvable_fixed_span_shifts  real  rename → test_fit_invariant_to_fixed_span_shifts
test_selection_is_invariant_to_resolvable_fixed_span_shifts  performative: Repeats fixed-span shift invariance from test_fit_is_invariant_to_resolvable_fixed_span_shifts via select_random_effects_design  rename → test_selection_invariant_to_fixed_span_shifts
test_signals_inside_the_fixed_span_are_no_residual_signal  real  rename → test_fixed_span_signals_have_no_residual
test_shift_that_destroys_the_residual_is_no_residual_signal  real  rename → test_destructive_shift_has_no_residual
test_ill_conditioned_saturated_fixed_span_signal_is_no_residual_signal  real  rename → test_ill_conditioned_fixed_span_no_residual
test_fit_is_invariant_to_shifts_in_a_fixed_span_of_unequal_units  real  rename → test_fit_invariant_to_unequal_unit_shifts
test_tiny_unit_fixed_column_still_costs_a_degree_of_freedom  performative: Subsumed by test_fit_does_not_depend_on_fixed_column_units, which checks restricted_dof across a wider 1e-20 to 1e15 scale spread  rename → test_tiny_fixed_column_uses_dof
test_residual_below_the_span_uncertainty_is_unresolved  real  rename → test_residual_below_span_uncertainty_unresolved
test_collinear_fixed_design_alone_does_not_make_a_fit_unresolved  real  rename → test_collinear_fixed_design_stays_resolved
```

## [tests/test_reml_criterion.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_criterion.py) (1 flagged of 7: 0 performative, 1 rename)

```text
test_joint_value_and_slope_match_separate_evaluations  real  rename → test_joint_value_and_slope_match_separate
```

## [tests/test_reml_plugin_calibration.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_plugin_calibration.py) (6 flagged of 6: 0 performative, 6 rename)

```text
test_estimated_rho_preserves_matched_model_recovery_and_null_tail  real  rename → test_plugin_rho_preserves_recovery_and_null
test_null_library_winners_are_not_a_significance_test  real  rename → test_null_winners_not_significance_test
test_heterogeneous_noise_is_a_pooled_variance_not_each_runs_variance  real  rename → test_heterogeneous_noise_pools_variance
test_omitted_smooth_task_signal_contaminates_noise_autocorrelation  real  rename → test_omitted_smooth_task_inflates_rho
test_group_heterogeneous_rho_is_not_recovered_by_one_pooled_scalar  real  rename → test_heterogeneous_group_rho_pooling
test_correlated_random_effects_require_their_covariance_factor  real  rename → test_correlated_random_effects_need_factor
```

## [tests/test_reml_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_properties.py) (1 flagged of 10: 0 performative, 1 rename)

```text
test_appending_random_column_inside_fixed_span_changes_nothing  real  rename → test_random_column_in_fixed_span_invariant
```

## [tests/test_reml_scientific_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_scientific_properties.py) (6 flagged of 7: 0 performative, 6 rename)

```text
test_known_orthogonal_energy_survives_random_projection  real  rename → test_orthogonal_energy_survives_projection
test_pooled_likelihood_and_score_match_independent_covariance  real  rename → test_pooled_criterion_and_slope_match_dense
test_searched_likelihood_beats_independent_feasible_points  real  rename → test_minimize_ratio_beats_feasible_grid
test_confounding_requires_full_rank_and_a_common_group_scale  real  rename → test_confounding_rank_and_scale_conditions
test_ar1_moment_polynomials_match_dense_restricted_traces  real  rename → test_ar1_moments_match_dense_traces
test_reml_is_invariant_to_ar1_time_reversal_at_high_rank  real  rename → test_reml_invariant_to_ar1_time_reversal
```

## [tests/test_reml_scientific_regressions.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_scientific_regressions.py) (3 flagged of 5: 0 performative, 3 rename)

```text
test_full_restricted_random_rank_has_no_orthogonal_remainder  real  rename → test_full_rank_random_has_no_remainder
test_fit_matches_its_covariance_and_a_better_feasible_point  real  rename → test_saturated_fit_matches_direct_criterion
test_flat_ar1_moment_curve_does_not_produce_a_rho_estimate  real  rename → test_flat_ar1_moment_curve_yields_nan_rho
```

## [tests/test_reml_search.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_search.py) (5 flagged of 24: 2 performative, 3 rename)

```text
test_neighbour_bracket_shows_sign_change_for_interior_optima  real  rename → test_interior_optima_bracket_slope_sign
test_budget_below_one_feature_falls_back_to_single_features  real  rename → test_tiny_budget_uses_single_feature_batches
test_improvement_within_rounding_noise_does_not_beat_zero  real  rename → test_rounding_noise_does_not_beat_zero
test_identifiable_optimum_is_not_flagged  performative: Trivial negative check on ordinary input already covered by test_improvement_within_rounding_noise_does_not_beat_zero  name ok
test_upper_edge_is_a_case_of_unrefined  performative: Repeats test_reml.py::test_unrefined_flag_covers_the_upper_edge_and_is_read_only on identical input via minimize_ratio  name ok
```

## [tests/test_reml_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_selection.py) (6 flagged of 18: 1 performative, 5 rename)

```text
test_invalid_candidate_message_names_candidate_and_group  real  rename → test_invalid_candidate_error_names_indices
test_winner_and_gap_match_per_candidate_fits_in_every_order  real  rename → test_selection_matches_fits_in_any_order
test_selection_reports_features_with_a_truncated_candidate  real  rename → test_selection_flags_truncated_candidate
test_selection_carries_the_winning_fit_unrefined_flag  real  rename → test_selection_propagates_winner_unrefined
test_untruncated_selection_has_no_flag  performative: Repeats the False-flag check on ordinary features in test_selection_reports_features_with_a_truncated_candidate  name ok
test_losing_interior_fallback_makes_selection_provisional  real  rename → test_losing_fallback_sets_any_unrefined
```

## [tests/test_reml_terms.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_reml_terms.py) (2 flagged of 13: 0 performative, 2 rename)

```text
test_spectral_norm_of_rank_deficient_and_zero_matrices  real  rename → test_spectral_norm_rank_deficient_and_zero
test_spectral_norm_decomposes_the_smaller_gram_matrix  real  rename → test_spectral_norm_uses_smaller_gram
```

## [tests/test_removed_shims.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_removed_shims.py) (2 flagged of 2: 2 performative, 0 rename)

```text
test_retired_name_is_not_defined  performative: Asserts deleted legacy symbols stay absent via hasattr without testing live behavior  name ok
test_the_deprecation_module_is_gone  performative: Asserts a deleted private module fails to import without testing live behavior  name ok
```

## [tests/test_result_schemas.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_result_schemas.py) (3 flagged of 9: 1 performative, 2 rename)

```text
test_candidate_scores_name_the_grid_and_scientific_basis  real  rename → test_candidate_scores_grid_and_regularization
test_shared_trial_design_owns_its_input_table  performative: Repeats SharedTrialDesign ownership check already parametrized in test_result_classes_own_their_arrays  name ok
test_selected_trial_design_owns_arrays_and_rebuilt_matrices  real  rename → test_selected_trial_design_owns_rebuilt_matrices
```

## [tests/test_ridge_cv.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_cv.py) (4 flagged of 9: 2 performative, 3 rename)

```text
test_cv_matches_independent_augmented_ols_and_encoding  real  rename → test_cv_matches_augmented_ols_oracle
test_validation_targets_use_candidate_penalty  performative: weaker check of candidate validation targets already verified by test_cv_matches_independent_augmented_ols_and_encoding  name ok
test_fold_record_takes_predictor_means_from_the_fold_design  performative: monkeypatches EncodingDesign.score to check which internal object supplies identical predictor_means  rename → test_fold_provenance_predictor_means
test_prepared_run_betas_preserve_feature_order_and_candidate_independence  real  rename → test_prepared_run_betas_order_and_reuse
```

## [tests/test_ridge_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_properties.py) (2 flagged of 2: 0 performative, 2 rename)

```text
test_normalized_ridge_monotonicity_scale_equivariance_and_nuisance_invariance  real  rename → test_normalized_ridge_invariants
test_fractional_ridge_exact_norm_ratio_and_equivariances  real  rename → test_fractional_ridge_invariants
```

## [tests/test_ridge_selection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_ridge_selection.py) (1 flagged of 12: 0 performative, 1 rename)

```text
test_anatomical_mask_and_sort_preserve_candidate_identity  real  rename → test_masked_selection_sorts_candidates
```

## [tests/test_selected_hrf_fit.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_selected_hrf_fit.py) (7 flagged of 10: 2 performative, 5 rename)

```text
test_canonical_only_matches_legacy_including_per_run_constant  real  rename → test_canonical_matches_legacy_with_constant_run
test_grouped_results_own_nested_metadata_and_record_designs  real  rename → test_grouped_results_ownership_and_provenance
test_selected_design_rebuilds_the_fitted_matrix_on_demand  real  rename → test_selected_design_rebuilds_matrix_on_demand
test_selected_design_rejects_pairs_that_were_not_fitted  real  rename → test_selected_design_rejects_unfitted_pairs
test_result_memory_does_not_scale_with_selected_hrf_count  real  rename → test_result_memory_independent_of_hrf_count
test_fit_run_returns_a_named_group_run_fit  performative: Pins private _fit_run return type and dataclass field list rather than caller-facing behavior  name ok
test_selected_trial_operation_takes_keywords_only  performative: Inspects private function signature via reflection for keyword-only parameters without running behavior  name ok
```

## [tests/test_shared_assembly.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_shared_assembly.py) (3 flagged of 4: 2 performative, 1 rename)

```text
test_assignment_fingerprint_is_the_little_endian_int64_digest  real  rename → test_assignment_fingerprint_little_endian_digest
test_run_fits_carry_implied_alphas_as_a_field  performative: Checks simple attribute copy from diagnostics and None default on private run-fit helpers  name ok
test_neither_single_trial_path_keeps_its_own_assembler  performative: Checks absent private helper names via hasattr without executing any behavior  name ok
```

## [tests/test_single_trial.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial.py) (10 flagged of 20: 4 performative, 6 rename)

```text
test_betas_and_pooled_r2_match_independent_augmented_ols  real  rename → test_betas_and_pooled_r2_match_augmented_ols
test_constant_features_keep_nan_positions_and_zero_sums  real  rename → test_constant_features_in_trial_fit
test_provenance_tracks_design_and_penalty_without_behavior_values  real  rename → test_provenance_tracks_design_and_penalty
test_known_rt_variability_with_ar_noise_and_nuisance_only_feature  real  rename → test_rt_recovery_with_ar_noise_and_null_features
test_nested_event_metadata_is_owned_on_every_result_access  real  rename → test_nested_event_metadata_deep_copied
test_ols_and_ridge_preserve_supported_trials_with_small_hrf_support  real  rename → test_small_hrf_support_trial_preserved
test_fit_single_trials_names_its_hrf_hrf_model  performative: Checks Python TypeError on retired hrf kwarg and discards fit_single_trials result  name ok
test_fit_selected_hrfs_names_its_input_hrf_selection  performative: Restates Python TypeError for missing or retired kwargs and discards valid call result  name ok
test_omitted_hrf_still_uses_canonical_default  performative: Checks trivial default hrf_model=spm; canonical default verified by test_betas_and_pooled_r2_match_independent_augmented_ols  name ok
test_trial_operations_can_run_without_public_wrappers  performative: Compares private functions against their own thin public wrappers; tautological against solver bugs  name ok
```

## [tests/test_single_trial_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_single_trial_design.py) (1 flagged of 10: 1 performative, 0 rename)

```text
test_rt_and_image_identity_have_no_design_effect  performative: Repeats RT/stimulus-ID invariance via compile_trial_run; covered end-to-end by test_rt_and_stimulus_ids_never_change_fit  name ok
```

## [tests/test_sobol_hrf_library.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_sobol_hrf_library.py) (4 flagged of 11: 1 performative, 3 rename)

```text
test_default_matches_approved_preview_and_canonical_anchor  real  rename → test_sobol_default_shape_and_anchor
test_seed_controls_library_identity_without_affecting_global_rng  real  rename → test_sobol_seed_and_rng_isolation
test_expanded_library_records_its_grid  performative: Asserts a single hardcoded origin dict constant with no surrounding behavioral context  name ok
test_origin_cannot_be_changed_through_nested_values_or_the_source  real  rename → test_origin_nested_values_are_immutable
```

## [tests/test_software.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_software.py) (2 flagged of 4: 0 performative, 2 rename)

```text
test_source_import_does_not_require_own_distribution_metadata  real  rename → test_source_import_without_package_metadata
test_software_environment_lists_interpreter_platform_and_packages  real  rename → test_software_environment_fields_and_versions
```

## [tests/test_task_design.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_design.py) (3 flagged of 18: 1 performative, 2 rename)

```text
test_modulator_has_no_center_option  performative: Checks TypeError for a nonexistent kwarg and duplicates Modulator.to_dict from test_task_model  name ok
test_categorical_expansion_builds_reference_coded_indicators  real  rename → test_categorical_expansion_reference_coding
test_categorical_columns_match_nilearn_on_hand_built_conditions  real  rename → test_categorical_columns_match_manual_conditions
```

## [tests/test_task_detection.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_detection.py) (7 flagged of 18: 3 performative, 4 rename)

```text
test_string_and_mixed_dtype_trial_types_become_one_level_set  real  rename → test_detection_string_and_mixed_trial_types
test_explicit_categorical_resolves_levels_and_checks_reference  real  rename → test_explicit_categorical_resolves_levels
test_detection_takes_any_multilevel_trial_type_without_a_note  real  rename → test_multilevel_trial_type_produces_no_note
test_detection_keeps_binary_trial_type_written_as_text  performative: Duplicates string trial_type detection and empty-note checks in test_string_and_mixed_dtype_trial_types_become_one_level_set  name ok
test_notes_are_only_for_automatic_detection  performative: Uses multilevel trial_type that never emits notes anyway, leaving explicit-modulator suppression untested  name ok
test_rt_duration_model_adds_the_duration_regressor  performative: Repeats ConsDurRTDur from test_rt_model_names_choose_how_response_time_enters to check regressor_names already covered in test_event_scaling  name ok
test_rt_model_without_rt_ignores_a_missing_response_time_column  real  rename → test_no_rt_model_allows_missing_rt
```

## [tests/test_task_model.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_task_model.py) (4 flagged of 20: 0 performative, 4 rename)

```text
test_fingerprint_is_sha256_of_canonical_dict_and_changes_with_settings  real  rename → test_task_model_fingerprint
test_categorical_levels_are_sorted_and_reference_defaults_to_first  real  rename → test_categorical_level_sorting_and_default_ref
test_task_model_expands_and_rejects_unresolved_or_duplicate_names  real  rename → test_task_model_categorical_validation
test_to_dict_and_fingerprint_record_kind_levels_and_reference  real  rename → test_categorical_serialization_and_fingerprint
```

## [tests/test_trial_encoding.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding.py) (6 flagged of 22: 1 performative, 5 rename)

```text
test_predictions_and_pooled_loss_match_independent_ols  real  rename → test_pooled_loss_matches_independent_ols
test_validation_covariates_do_not_change_training_transform  real  rename → test_validation_covariates_isolated
test_trial_predictors_select_modulator_columns_in_model_order  real  rename → test_trial_predictors_column_order
test_trial_predictors_follow_the_task_model  performative: repeats column selection check already asserted in test_trial_predictors_emit_indicator_columns_with_missing_as_nan  name ok
test_trial_predictors_make_nonpositive_or_missing_rt_nan  real  rename → test_trial_predictors_nonpositive_rt_to_nan
test_trial_predictors_emit_indicator_columns_with_missing_as_nan  real  rename → test_trial_predictors_missing_categorical_as_nan
```

## [tests/test_trial_encoding_properties.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_trial_encoding_properties.py) (2 flagged of 2: 0 performative, 2 rename)

```text
test_within_run_encoding_is_invariant_to_run_shifts_and_predictor_scaling  real  rename → test_within_run_encoding_invariants
test_within_run_encoding_matches_dummy_variable_ols_with_unbalanced_missing_trials  real  rename → test_within_run_encoding_matches_dummy_ols
```

## [tests/test_within_run_cv_isolation.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/test_within_run_cv_isolation.py) (1 flagged of 2: 0 performative, 1 rename)

```text
test_only_informative_run_cannot_supply_training_rank  real  rename → test_fold_rank_excludes_held_out_run
```

## [tests/workflow/test_analysis.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_analysis.py) (5 flagged of 6: 0 performative, 5 rename)

```text
test_both_glms_match_independent_ols_and_keep_spatial_order  real  rename → test_glms_match_independent_ols
test_glm_model_and_selection_share_the_detected_task_model  real  rename → test_glm_and_selection_share_task_model
test_beta_series_without_response_time_has_no_rt_correlations  real  rename → test_beta_series_without_rt
test_beta_series_with_an_rt_duration_model_keeps_rt_correlations  real  rename → test_beta_series_rt_duration_keeps_rt_check
test_select_hrfs_without_splits_selects_on_all_runs_only  real  rename → test_select_hrfs_without_splits
```

## [tests/workflow/test_beta_series.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_beta_series.py) (10 flagged of 26: 0 performative, 10 rename)

```text
test_block_size_and_parallelism_preserve_global_choice  real  rename → test_parallel_block_size_preserves_cv
test_selection_model_leaves_predictors_and_fits_on_the_full_model  real  rename → test_selection_model_preserves_full_predictors
test_fraction_blocks_workers_and_missing_rt_preserve_results  real  rename → test_fractional_cv_parallel_and_missing_rt
test_outer_fraction_choices_and_training_coefficients_are_isolated  real  rename → test_fractional_outer_data_isolated
test_fit_beta_models_yields_one_model_per_hrf_and_estimator  real  rename → test_fit_beta_models_by_ridge_mode
test_cv_models_keep_rt_in_fits_and_predictors_when_selection_excludes_it  real  rename → test_cv_models_keep_rt_without_selection_rt
test_final_provenance_returns_new_records_without_mutating_input  real  rename → test_link_final_provenance_immutability
test_reml_nested_workflow_preserves_method_and_outer_isolation  real  rename → test_reml_nested_cv_isolation
test_cv_inner_folds_select_hrfs_with_the_selection_model  real  rename → test_cv_inner_folds_use_selection_model
test_cv_path_uses_the_session_blocks_without_constant_grayordinates  real  rename → test_cv_excludes_constant_grayordinates
```

## [tests/workflow/test_cli.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_cli.py) (17 flagged of 36: 7 performative, 11 rename)

```text
test_parser_builds_settings_with_defaults_and_overrides  real  rename → test_parser_defaults_and_overrides
test_run_writes_the_derivative_and_a_second_run_exits_one  real  rename → test_run_guards_existing_outputs
test_report_command_line_round_trips_through_the_parser  real  rename → test_report_command_line_round_trips
test_categorical_modulator_flag_round_trips  performative: Duplicates test_report_command_line_round_trips_through_the_parser and test_modulator_text_inverts_parse_modulator for categorical modulator round-tripping  name ok
test_skipping_a_stage_also_skips_the_stages_that_require_it  real  rename → test_skip_stage_cascades_to_dependents
test_settings_stay_strict_about_stage_requirements  performative: Duplicates test_invalid_settings_name_the_field in test_settings.py without exercising the CLI  name ok
test_overwrite_into_the_fmriprep_directory_is_refused  real  rename → test_overwrite_into_fmriprep_refused
test_dry_run_with_string_trial_type_expands_indicators  performative: Duplicates test_string_trial_type_is_expanded_into_indicators in test_run.py via the CLI dry-run entry point  rename → test_dry_run_string_trial_type_indicators
test_malformed_confounds_exit_two  performative: Duplicates test_loading_errors_become_input_errors in test_run.py and test_input_problem_in_any_session_stops_before_fitting via CLI  name ok
test_errors_during_fitting_propagate_with_a_traceback  real  rename → test_fitting_errors_propagate
test_missing_surface_mesh_exits_two  performative: Duplicates test_missing_explicit_surface_mesh_stops_before_any_fitting in test_run.py via the CLI entry point  name ok
test_session_flag_takes_several_sessions_in_sorted_order  real  rename → test_session_flag_sorts_multiple_sessions
test_one_session_still_builds_its_settings  performative: Single-session parsing is already covered by test_parser_builds_settings_with_defaults_and_overrides and single-session CLI runs  name ok
test_input_problem_in_any_session_stops_before_fitting  real  rename → test_session_input_error_stops_before_fitting
test_existing_outputs_in_any_session_stop_before_fitting  real  rename → test_existing_outputs_stop_before_fitting
test_rt_model_flag_round_trips_through_the_command_line  real  rename → test_rt_model_flag_round_trips
test_duration_modulator_flag_round_trips  performative: Duplicates test_report_command_line_round_trips_through_the_parser and test_modulator_text_inverts_parse_modulator for duration modulator round-tripping  name ok
```

## [tests/workflow/test_example_notebook.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_example_notebook.py) (3 flagged of 3: 0 performative, 3 rename)

```text
test_walkthrough_reads_maps_and_matches_trials_to_beta_rows  real  rename → test_walkthrough_executes_stages
test_walkthrough_reports_preflight_problems_without_writing  real  rename → test_walkthrough_preflight_failure
test_parallel_walkthrough_fits_hrfs_and_glms_in_workers  real  rename → test_parallel_walkthrough_matches_serial
```

## [tests/workflow/test_files.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_files.py) (5 flagged of 13: 0 performative, 5 rename)

```text
test_confounds_use_24_motion_top_six_combined_components_and_cosines  real  rename → test_select_confounds_columns
test_fewer_than_six_retained_combined_components_is_an_error  real  rename → test_confounds_require_six_compcor_components
test_bids_labels_need_the_entity_prefix_and_alphanumerics  real  rename → test_bids_label_validation
test_reaction_times_keep_clean_columns_and_require_them_by_default  real  rename → test_reaction_times_default_required
test_missing_ok_reaction_times_tolerate_absent_or_text_values  real  rename → test_reaction_times_missing_ok
```

## [tests/workflow/test_inputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_inputs.py) (12 flagged of 23: 2 performative, 12 rename)

```text
test_run_missing_a_level_is_an_input_error_naming_the_run  real  rename → test_run_missing_level_raises_input_error
test_load_session_detects_the_model_and_builds_the_glm  real  rename → test_load_session_and_build_glm
test_hrf_only_loading_needs_two_runs_not_two_per_parity  real  rename → test_hrf_only_loading_run_minimum
test_run_without_the_declared_levels_is_an_input_error  performative: Duplicates test_run_missing_a_level_is_an_input_error_naming_the_run by triggering the same missing-level InputError under automatic detection  rename → test_run_missing_declared_levels_error
test_glm_does_not_treat_malformed_rt_text_as_missing  real  rename → test_glm_rejects_malformed_rt_text
test_trimming_keeps_acquisition_times_and_matches_confounds  real  rename → test_trimming_preserves_times_and_confounds
test_missing_modulator_column_in_a_session_is_an_input_error  real  rename → test_missing_modulator_column_error
test_automatic_trial_type_with_missing_values_is_an_input_error  performative: Superseded by test_auto_trial_type_with_missing_rows_names_run_count_and_remedy, which tests the same error plus count and remedy hints  rename → test_auto_trial_type_missing_value_error
test_explicit_trial_type_stays_strict_and_names_the_run  real  rename → test_explicit_trial_type_error_names_run
test_auto_trial_type_with_missing_rows_names_run_count_and_remedy  real  rename → test_auto_trial_type_missing_rows_remedy
test_explicit_modulators_get_no_automatic_detection_hint  real  rename → test_explicit_modulator_omits_auto_hint
test_numeric_trial_type_on_strings_suggests_categorical  real  rename → test_numeric_trial_type_suggests_categorical
```

## [tests/workflow/test_outputs.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_outputs.py) (17 flagged of 34: 4 performative, 15 rename)

```text
test_scalar_map_names_the_space_descriptor_and_statistic  performative: Checks BIDS path formatting already verified by test_activation_exports_preserve_map_names_axis_and_values  rename → test_scalar_map_path_format
test_activation_exports_preserve_map_names_axis_and_values  real  rename → test_activation_exports_roundtrip
test_beta_model_writer_omits_rt_correlations_without_rt  real  rename → test_beta_model_writer_without_rt
test_metadata_records_the_task_model_fingerprint  performative: Checks a single attribute copy from task_model into metadata dict  name ok
test_metadata_records_time_on_task_hrf_normalization  performative: Asserts a single hardcoded constant string in metadata with no varying behavior  name ok
test_metadata_records_settings_runs_task_model_skips_and_report  real  rename → test_metadata_manifest_fields
test_metadata_rt_check_follows_the_rt_selection_switch  real  rename → test_metadata_rt_check_switch
test_save_workflow_publishes_every_stage_and_the_report  real  rename → test_save_workflow_publishes_all_stages
test_save_workflow_keeps_another_sessions_dataset_description  real  rename → test_save_workflow_preserves_dataset_description
test_overwrite_removes_only_stale_files_boldtailor_listed  real  rename → test_overwrite_removes_only_listed_stale_files
test_overwrite_without_an_earlier_artifact_list_deletes_nothing  real  rename → test_overwrite_without_manifest_keeps_files
test_overwrite_ignores_listed_paths_outside_the_output_dir  real  rename → test_overwrite_ignores_external_manifest_paths
test_hrf_boundary_table_is_the_pooled_summary_as_a_frame  performative: Restates pd.DataFrame wrapper around hrf_boundary_summary plus a None guard clause  rename → test_hrf_boundary_table_frame
test_workflow_artifacts_are_the_published_set_less_report_and_description  real  rename → test_workflow_artifacts_match_published_set
test_metadata_records_undefined_bound_fractions_as_null  real  rename → test_metadata_undefined_bound_fractions_null
test_two_sessions_publish_into_one_output_dir_under_error  real  rename → test_two_tasks_share_output_dir
test_metadata_drops_the_rt_duration_regressor_from_selection_when_asked  real  rename → test_metadata_excludes_rt_duration_from_selection
```

## [tests/workflow/test_package_layout.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_package_layout.py) (2 flagged of 2: 1 performative, 1 rename)

```text
test_workflow_package_is_importable  performative: Only checks boldtailor.workflow imports, already verified by every workflow test file  name ok
test_matplotlib_is_a_runtime_dependency_and_the_script_is_declared  real  rename → test_pyproject_deps_and_cli_script
```

## [tests/workflow/test_plots.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_plots.py) (8 flagged of 10: 1 performative, 7 rename)

```text
test_library_figure_has_one_black_canonical_curve_and_colorbar  real  rename → test_library_figure_layout
test_glm_comparison_uses_paired_values_and_signed_difference  real  rename → test_glm_comparison_paired_differences
test_parameter_agreement_excludes_unpaired_and_constant_values  real  rename → test_parameter_agreement_filtering
test_curve_agreement_uses_same_grayordinates_for_every_comparison  real  rename → test_curve_agreement_common_mask
test_activation_histogram_draws_one_finite_histogram_per_model  real  rename → test_activation_histogram_multi_model
test_rt_check_figure_is_none_without_reaction_times  performative: Verifies a trivial guard clause returning None when reaction times are absent  name ok
test_rt_check_figure_plots_even_run_points_at_best_odd_vertex  real  rename → test_rt_check_figure_split_selection
test_fraction_selection_figure_has_one_bar_panel_per_model  real  rename → test_fraction_selection_figure_panels
```

## [tests/workflow/test_records.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_records.py) (4 flagged of 6: 2 performative, 2 rename)

```text
test_assembled_results_are_frozen_dataclasses  performative: Inspects frozen/eq dataclass decorator flags; immutability is already tested on instances  name ok
test_cv_result_carries_one_regularization_through_every_record  real  rename → test_cv_result_regularization_consistency
test_outer_evaluation_is_complete_when_it_is_returned  real  rename → test_outer_evaluation_completeness
test_beta_model_reads_fractional_from_the_fit  performative: Checks trivial property forwarding already covered by test_fit_beta_models_yields_one_model_per_hrf_and_estimator  name ok
```

## [tests/workflow/test_reml_workflow.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_reml_workflow.py) (1 flagged of 5: 0 performative, 1 rename)

```text
test_reml_workflow_publishes_likelihood_maps_and_report  real  rename → test_reml_workflow_publishes_maps_and_report
```

## [tests/workflow/test_report.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_report.py) (8 flagged of 13: 3 performative, 6 rename)

```text
test_report_has_a_section_per_stage_embedded_figures_and_a_manifest  real  rename → test_report_structure_and_embedding
test_embed_png_wraps_encoded_bytes_without_rendering  performative: Tests a trivial base64 string wrapper already covered by test_report_has_a_section_per_stage_embedded_figures_and_a_manifest  name ok
test_command_line_always_names_the_dataset_and_omits_defaults  real  rename → test_command_line_omits_defaults
test_command_line_quotes_paths_with_spaces  performative: Duplicates space-quoting check already verified via shlex.split in test_command_line_reflects_non_default_settings  name ok
test_report_shows_inputs_hrf_reliability_and_ridge_tables  real  rename → test_report_stage_tables
test_report_lists_categorical_levels_and_reference_escaped  real  rename → test_report_escapes_categorical_levels
test_report_sections_can_render_from_explicit_inputs  performative: Calls private _bodies to repeat glm/skipped/manifest assertions from test_report_has_a_section_per_stage_embedded_figures_and_a_manifest  rename → test_report_explicit_inputs
test_delta_r2_difference_surface_is_embedded_in_the_glm_section  real  rename → test_report_glm_surface_figure_order
```

## [tests/workflow/test_run.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_run.py) (14 flagged of 25: 3 performative, 12 rename)

```text
test_reliability_is_skipped_with_a_reason_when_a_parity_is_short  real  rename → test_reliability_skipped_on_short_parity
test_ridge_cv_with_a_short_parity_stops_before_any_fitting  real  rename → test_ridge_cv_short_parity_stops_early
test_second_run_into_the_same_output_stops_before_loading  real  rename → test_second_run_requires_overwrite
test_describe_inputs_reports_the_problems_a_run_would_hit  real  rename → test_describe_inputs_reports_problems
test_string_trial_type_run_writes_indicator_maps_and_describes_them  real  rename → test_string_trial_type_maps_and_report
test_run_missing_a_level_is_an_input_error_naming_the_run_once  real  rename → test_missing_level_names_run_once
test_ridge_cv_without_modulators_stops_before_any_fitting  real  rename → test_ridge_cv_no_modulators_stops_early
test_missing_explicit_surface_mesh_stops_before_any_fitting  real  rename → test_missing_surface_mesh_stops_early
test_missing_or_ambiguous_meshes_skip_surface_figures_with_a_note  real  rename → test_missing_or_ambiguous_meshes_skip_figures
test_fractional_cv_tunes_with_categorical_trial_type_indicators  real  rename → test_fractional_cv_with_categorical_indicators
test_glm_stage_requires_selected_hrfs  performative: Only checks a None guard clause on private helper _fit_glms  name ok
test_summary_stage_requires_fitted_beta_models  performative: Only checks an empty-dict guard clause on private helper _summarize_betas  name ok
test_glm_stage_returns_results_without_populating_session  performative: Tests internal non-mutation of private _fit_glms rather than caller-visible workflow behavior  rename → test_glm_stage_leaves_session_unchanged
test_surface_maps_include_delta_r2_differences_for_every_fitted_pair  real  rename → test_surface_maps_delta_r2_differences
```

## [tests/workflow/test_settings.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_settings.py) (7 flagged of 23: 2 performative, 5 rename)

```text
test_explicit_paths_are_expanded_and_kept  performative: Only checks attribute copy of an absolute output_dir without testing path expansion  name ok
test_settings_reject_modulators_the_cli_cannot_express  real  rename → test_settings_reject_unexpressible_modulators
test_event_scaling_settings_are_validated_and_recorded  real  rename → test_event_scaling_validation_and_to_dict
test_detected_task_model_carries_the_workflow_scaling  real  rename → test_detect_task_model_carries_scaling
test_rt_model_defaults_to_automatic_detection  performative: Checks trivial default attribute and dataclass inequality; covered by test_rt_model_round_trips_and_feeds_task_detection and workflow runs  name ok
test_settings_reject_rt_model_with_explicit_modulators  real  rename → test_settings_reject_rt_model_with_modulators
test_settings_reject_rt_duration_model_with_peak_scaling  real  rename → test_rt_duration_rejects_peak_scaling
```

## [tests/workflow/test_surfaces.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_surfaces.py) (7 flagged of 10: 0 performative, 7 rename)

```text
test_discovery_uses_fslr_meshes_and_supports_explicit_paths  real  rename → test_surface_mesh_discovery
test_surface_figure_keeps_signed_shared_scale_and_missing_data  real  rename → test_surface_figure_signed_shared_scale
test_empty_cortex_renders_without_warnings_and_preserves_negative_r2  real  rename → test_surface_r2_scale_edge_cases
test_delta_r2_differences_pairs_models_by_estimator_suffix  real  rename → test_delta_r2_differences_pairing
test_delta_r2_difference_scale_is_symmetric_and_ignores_volume  real  rename → test_delta_r2_difference_surface_scale
test_all_nan_delta_r2_difference_falls_back_to_unit_scale  real  rename → test_all_nan_delta_r2_difference_scale
test_discovery_prefers_plain_mesh_over_its_desc_preproc_twin  real  rename → test_discovery_prefers_plain_mesh_over_preproc
```

## [tests/workflow/test_synthetic_bids.py](file:///Users/poldrack/Dropbox/code/boldtailor/tests/workflow/test_synthetic_bids.py) (1 flagged of 1: 1 performative, 1 rename)

```text
test_make_six_runs_does_not_crash  performative: Only runs test fixture helper already exercised by six_run_dataset tests without asserting any behavior  rename → test_make_six_runs_in_subprocess
```
