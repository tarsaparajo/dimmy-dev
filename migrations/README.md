---
schema_version: "1.0"
last_updated: "2026-08-21"
total_migrations: 166
---

# Migrations Index

> Indice canonico de migracoes do plugin Dimmy Dev. Cada entrada lista uma migracao **um-para-um** entre versoes consecutivas. Consumido pela skill `/migrate-project` para identificar cadeia de migracoes pendentes a partir de `metadata.yaml#plugin_version` do projeto materializado.

## Como funciona

- O plugin gera entrada em `migrations/v{X}-to-v{Y}.md` quando uma release afeta projetos materializados (mudanca em schema, layout, frontmatter contract, etc).
- `/migrate-project` le este indice, identifica cadeia entre `metadata.yaml#plugin_version` e versao corrente do plugin, e aplica cada migracao em sequencia com human-gate.
- Versoes patch que **nao** afetam projetos materializados nao geram arquivo de migracao — a cadeia "salta".
- Schema canonico das entradas: `schemas/plugin/migration-impact-schema.md`.

## Migracoes registradas

| From | To | Triggers | Complexity | Auto |
|------|----|----------|------------|------|
| 1.2.3 | 1.3.0 | metadata_yaml_schema, hook_contract, folder_layout | moderate | false |
| 1.3.0 | 1.3.1 | hook_contract | trivial | true |
| 1.3.1 | 1.3.2 | chain_continuity_bump | trivial | true |
| 1.3.2 | 1.3.3 | metadata_yaml_schema | trivial | true |
| 1.3.3 | 1.4.0 | briefing_form_contract, cohesive_fragmentation_for_briefing | medium | false |
| 1.4.0 | 1.4.1 | chain_continuity_bump | trivial | true |
| 1.4.1 | 1.4.2 | override_ttl_enforcement, p17_size_check, phase_2_inherited_gate_refinement | trivial | true |
| 1.4.2 | 1.5.0 | audit_e2e_critical_C1_to_C5, audit_e2e_important_I1_to_I6, audit_e2e_minor_cleanups, graph_schema_version_alignment, heartbeat_warned_legacy_to_timestamp, branch_intent_drift_severity_default_critical, track_cleanup_purge_artifacts_flag, brain_map_auto_fix_mode | low | true |
| 1.5.0 | 1.5.1 | chain_continuity_bump | trivial | true |
| 1.5.1 | 1.5.2 | chain_continuity_bump | trivial | true |
| 1.5.2 | 1.6.0 | chain_continuity_bump | trivial | true |
| 1.6.0 | 1.6.1 | chain_continuity_bump | trivial | true |
| 1.6.1 | 1.7.0 | briefing_consolidated_deprecation, branch_folder_numbering, timestamp_protocol_adoption, product_taxonomy_glossary | medium | true |
| 1.7.0 | 1.8.0 | core_folder_governance, empirical_anchor_edges, core_artifact_header_injection, ingest_from_core_mode, core_drift_radar, project_root_claude_md_template | medium | true |
| 1.8.0 | 1.8.1 | chain_continuity_bump | trivial | true |
| 1.8.1 | 1.9.0 | single_repo_canonical, committer_canonical_live, project_root_claude_md_live, project_structure_curator_agent, canonical_description_node_index | medium | true |
| 1.9.0 | 1.9.1 | chain_continuity_bump | trivial | true |
| 1.9.1 | 1.10.0 | abstraction_capability_briefing_and_portal | trivial | true |
| 1.10.0 | 1.11.0 | modeling_portal_per_lens, abstraction_foresight_gate, portal_reviewer | trivial | true |
| 1.11.0 | 1.12.0 | abstraction_portal_multi_platform_coverage | trivial | true |
| 1.12.0 | 1.13.0 | modeling_portal_canonical, framework_deprecation, dag_portal_sync_protocol, per_platform_agentic_refinement, empirical_canonical_introduction | major | partial |
| 1.13.0 | 1.14.0 | doctrinal_only_gdd_and_schema_first_presentation | trivial | true |
| 1.14.0 | 1.15.0 | canonical_identifier_renaming_empirical_canonize | trivial | true |
| 1.15.0 | 1.16.0 | dag_portal_sync_resolution | trivial | true |
| 1.16.0 | 1.17.0 | strategic_mapping_capability_introduction | trivial | true |
| 1.17.0 | 1.18.0 | pt_alias_removal_empirico_canonizar | trivial | true |
| 1.18.0 | 1.19.0 | folder_layout, frontmatter_contract | moderate | true |
| 1.19.0 | 1.20.0 | folder_layout, frontmatter_contract | moderate | true |
| 1.20.0 | 1.21.0 | harness_engineering_suite_introduction, eval_driven_development | minor | true |
| 1.21.0 | 1.22.0 | code_quality_principles_catalog, dynamic_claude_md_via_dag | minor | true |
| 1.22.0 | 1.23.0 | lens_32_static_code_quality, quality_skill, impl_reviewer_static_finding | minor | true |
| 1.23.0 | 1.23.1 | sweep_31_to_32_lentes, migrations_index_completeness, audit_only | trivial | true |
| 1.23.1 | 1.24.0 | strategic_mapping_agnose_doctrine_v200, lens_21_harness_skills_consumption, sweep_31_lentes_portal_first, skills_protocols_namespace, strategic_brain_unmap | moderate | true |
| 1.24.0 | 1.24.1 | cosmetics_briefing_resolver_doc, marketplace_convention | trivial | true |
| 1.24.1 | 1.25.0 | audit_e2e_drift_retification, plugin_coherence_new_modes, lens_evidence_audit_capability, deprecate_lifecycle_terminal, cross_lens_invariants_schemas, non_user_invocable_positive_marker_propagation | low | true |
| 1.25.0 | 1.26.0 | lens_32_phase_2_integration, phase_2_bumped_14_to_15, onda_8_narrative_includes_lens_32 | low | true |
| 1.26.0 | 1.27.0 | security_posture_designer, core_security_folder, security_domains_protocol_skill, lens_16_consumes_security, readiness_soft_security_recommendation | low | true |
| 1.27.0 | 1.28.0 | e2e_audit_propagation, hook_dual_header_root_fix, canonical_topic_remap, wave_reviewer_canonical_core_consumption, six_lenses_consume_system_planes, foresight_security_composition, briefing_radar_security_finding, skills_recount_61 | low | true |
| 1.28.0 | 1.29.0 | substrate_agents_md_primary, claude_md_symlink, multiprovider_enablement, opencode_codex_adapters, frontmatter_transform_contract, substrate_filename_mode_field | moderate | true |
| 1.29.4 | 1.30.0 | private_bundle_namespacing, opencode_install_layout_change, codex_install_layout_change, codex_hook_command_path_rewrite | simple | false |
| 1.30.2 | 1.31.0 | namespacing_exception_doc, provenance_stamp_install_state, version_evolution_ledger | simple | true |
| 1.31.0 | 1.32.0 | chain_continuity_bump | trivial | true |
| 1.32.0 | 1.33.0 | chain_continuity_bump | trivial | true |
| 1.33.0 | 1.34.0 | graph_schema, metadata_yaml_schema, folder_layout | complex | false |
| 1.34.0 | 1.35.0 | chain_continuity_bump | trivial | true |
| 1.35.0 | 1.35.1 | chain_continuity_bump | trivial | true |
| 1.35.1 | 1.36.0 | chain_continuity_bump | trivial | true |
| 1.36.0 | 1.37.0 | chain_continuity_bump | trivial | true |
| 1.37.0 | 1.38.0 | graph_projection_format | moderate | false |
| 1.38.0 | 1.39.0 | chain_continuity_bump | trivial | true |
| 1.39.0 | 1.40.0 | chain_continuity_bump | trivial | true |
| 1.40.0 | 1.41.0 | chain_continuity_bump | trivial | true |
| 1.41.0 | 1.42.0 | chain_continuity_bump | trivial | true |
| 1.42.0 | 1.43.0 | architecture_vision_capability, harness_and_system_planes_production_protocols, impl_layer_fidelity_contract, langchain_langgraph_overlay_removal | low | true |
| 1.43.0 | 1.43.1 | chain_continuity_bump | trivial | true |
| 1.43.1 | 1.43.2 | chain_continuity_bump | trivial | true |
| 1.43.2 | 1.43.3 | chain_continuity_bump | trivial | true |
| 1.43.3 | 1.44.0 | devops_delivery_capability, impl_devops_executor, devops_required_task_flag, lens_23_25_consume_devops, gate_stack_platform_signals | low | true |
| 1.44.0 | 1.45.0 | security_production_protocol, security_posture_pre_gate, impl_security_consumption, security_fidelity_gap_finding, compliance_folding_domain_11 | low | true |
| 1.45.0 | 1.46.0 | data_vision_capability, data_vision_domains_protocol, lens_03_26_consume_data_vision, impl_data_vision_consumption, data_vision_fidelity_gap_finding | low | true |
| 1.46.0 | 1.47.0 | launch_readiness_scope, frontend_nfr_fidelity_gap_finding, api_contract_protocol_skill, contract_fidelity_gap_finding, status_transversal_family_display, housekeeping_doc_drift_retification | low | true |
| 1.47.0 | 1.48.0 | deepen_briefing_depth_auditor, deepen_opacity_classes_protocol, briefing_depth_gaps_open_finding, transversal_family_anti_ordinal_doctrine, coherence_check_category_w, transversal_agents_frontmatter_normalization, architecture_gate_cohesive_runtime_read | low | true |
| 1.48.0 | 1.49.0 | wireframe_structural_intent, wave5_design_canonical_consumption, storybook_360_coproduction, stack_gate_storybook_reminder, marketing_expression_dial, asset_treatment_workflow, image_provider_openrouter_migration, generate_image_background_flag | low | true |
| 1.49.0 | 1.50.0 | wave_reviewer_severity_by_lens_role, architecture_vision_lens_consumption, architecture_vision_gate_consumption, architecture_vision_canonical_not_consulted_finding, architecture_vision_fidelity_gap_finding, lens_21_harness_consumption_promoted, secondary_lenses_wiring_batch_1, product_vision_canonical_topic_remap, readiness_harness_system_planes_soft_findings, foresight_proposes_architecture_vision | low | true |
| 1.50.0 | 1.51.0 | art_direction_l4_multi_tier, design_taxonomy_responsive_vocabulary_8b, lens_06_responsive_axes, lens_07_graphics_motion_axes, dag_rederived_from_portal, sdd_frontend_profile_optional, responsive_fidelity_gap_finding, stack_gate_freezes_motion_graphics, spec_reviewer_substrate_dod_design_categories, bug_log_stochastic_golden_push, evolving_router_git_landing_step, evolving_router_branch_abandonment, evolving_router_branch_collision, evolving_feature_design_ripple, evolving_bugfix_stochastic_golden, impl_reviewer_lens_divergence_escalation, qa_orchestrator_fix_suggestion, marketplace_version_bump_target_a6, component_count_corrections | low | true |
| 1.51.0 | 1.52.0 | sdd_transversal_bindings_block, sdd_pipeline_section_18, sdd_slice_consolidate_transversal_step, sdd_stochastic_reads_core_harness, sdd_substrate_plane_ref, spec_reviewer_transversal_binding_gap, experience_stack_protocol_skill, lens_07_interaction_library_axes, lens_21_agentic_ladder_graph_tiering_axes, dag_rederived_from_portal, wireframe_enum_rich_interaction_intents, stack_gate_experience_stack_sweep, harness_complexity_ladder, harness_graph_orchestration_archetypes, harness_model_right_sizing_per_node, design_system_derived_consolidation, design_consolidate_mode, design_system_canonical_topic_remap, secondary_lenses_transversal_wiring_batch_2 | low | true |
| 1.52.0 | 1.53.0 | content_writing_protocol_skill, impl_executor_content_route, impl_reviewer_content_fidelity_gap, impl_reviewer_i18n_externalization_gap, i18n_keys_from_day_one_guard, evolving_router_i18n_precheck, lens_29_native_localization_axes, lens_29_i18n_keys_day_one_axis, lens_19_tax_pricing_axes, lens_19_fase_2_leve, lens_19_schema_phase_2_fields, lens_26_cost_attribution_axis, dag_rederived_from_portal, phase2_lens_19_opt_in, readiness_launch_pricing_dimension, aws_knowledge_impl_executor, lens_23_mcp_block, impl_devops_iac_validation_wiring | low | true |
| 1.53.0 | 1.54.0 | content_writing_open_taxonomy, content_families_f1_f6, content_decoupage_protocol, content_writing_legal_human_gate, lens_29_inventory_axes, lens_29_content_surface_inventory_step, lens_29_schema_inventory_fields, dag_rederived_from_portal, slice_spec_content_profile, sdd_slice_content_profile_derivation, task_schema_content_task_details, sdd_planner_content_propagation, spec_reviewer_content_profile_gap, sdd_pipeline_section_19, impl_executor_content_route_rewrite, impl_backend_content_families, impl_frontend_content_families, impl_eval_executor_content_wiring, impl_reviewer_content_coverage_subtypes, impl_executor_stack_guard, impl_reviewer_stack_fidelity_gap, wave_reviewer_stack_adr_consistency_check, evolving_router_trunk_stack_reopen_note, sdd_slice_stack_adr_anchoring, secao_09_stack_read_note | low | true |
| 1.54.0 | 1.55.0 | product_tribunal_capability, product_tribunal_board_skill, product_tribunal_discipline_skills, product_tribunal_artifact_schema, product_tribunal_templates, canonical_topic_remap_product_tribunal, core_folder_protocol_product_tribunal, core_artifact_schema_topic_table, product_vision_pipeline_wiring | trivial | true |
| 1.55.0 | 1.56.0 | tribunal_protocol_engine_extraction, product_tribunal_strategic_intent_gate, product_tribunal_board_refactor, architecture_tribunal_capability, architecture_tribunal_discipline_skills, completeness_audit_capability, completeness_audit_requirements_elicitation, canonical_topic_remap_architecture_tribunal, canonical_topic_remap_completeness_audit, core_folder_protocol_two_topics, product_vision_architecture_vision_pipeline_wiring, deepen_boundary_map_completeness_sibling | trivial | true |
| 1.56.0 | 1.57.0 | chain_continuity_bump | trivial | true |
| 1.57.0 | 1.58.0 | task_status_lifecycle_done, impl_review_report_schema, eval_report_schema, bug_cycle_hardening, golden_home_app_p15, sdd_progress_track_aware_engine_fix, roadmap_lifecycle | trivial | true |
| 1.58.0 | 1.59.0 | deployment_gate_policy_schema, lens_25_deployment_gate_composition_axis, impl_devops_deploy_gate_materialization, model_selection_playbook_schema, impl_eval_executor_model_benchmark_sweep, task_schema_candidate_models, metadata_quality_thresholds_deploy_gate, waves_8_to_9_wording | trivial | true |
| 1.59.0 | 1.60.0 | solution_design_capability, solution_design_artifact_schema, solution_design_lens_consumption, lens_never_consumed_gap_radar, code_shape_read_path_l9_l10_l14_l18, code_shape_fidelity_gap, data_fidelity_gap | trivial | true |
| 1.60.0 | 1.61.0 | impl_architecture_gate_read_path, architecture_gate_fidelity_gap, impl_generic_empirical_read, task_implementation_record, impl_review_report_drift_detected, impl_orphan_log_refs_redirected, utf8_canonical_standard | trivial | true |
| 1.61.0 | 1.62.0 | council_dedicated_topic_reorg, council_idea_removal, component_orchestration_capability, component_orchestration_artifact_schema, component_orchestration_lens_consumption, pipeline_stages_readme_block, recommended_order_council_fix | trivial | true |
| 1.62.0 | 1.63.0 | core_drift_index_projection, index_yaml_transitions_projection, dependency_cycles_detection, briefing_graph_drift_table_removal | trivial | true |
| 1.63.0 | 1.64.0 | core_index_projection, pre_canonical_visibility_curator, product_defense_lens_consumption, product_defense_canonical_not_consulted, deferred_work_field, deferred_without_registration, impl_roadmap_defer_bridge, emoji_nivel3_rider | trivial | true |
| 1.64.0 | 1.65.0 | orphan_findings_detector, orphan_enums_detector, archived_abandoned_desync, lens_portal_consultation_index, adr_gate_status_accepted, unauthorized_canonization_emitter, system_planes_severity_role_based, brand_consumption_reclassified, gate_consolidation_unsynced_impl, wave_review_schema_findings_true_up, canonization_premature_emitter | trivial | true |
| 1.65.0 | 1.65.1 | chain_continuity_bump | trivial | true |
| 1.65.1 | 1.66.0 | evolving_transversal_route_f, branch_manifest_transversal_reruns, core_in_branch_reconciliation, branch_status_implementing_propagating_wired, transversal_rerun_code_read_path | trivial | true |
| 1.66.0 | 1.66.1 | chain_continuity_bump | trivial | true |
| 1.66.1 | 1.67.0 | section_anchor_cause_split, graph_schema_broken_cause_column, section_anchor_autofix_category | low | true |
| 1.67.0 | 1.68.0 | compliance_capability, core_compliance_folder, compliance_domains_protocol_skill, compliance_production_protocol_skill, compliance_folding_doctrine_reversal, security_domain_11_rescope, lens_20_consumes_compliance, impl_compliance_consumption, compliance_fidelity_gap_finding, data_vision_production_protocol | low | true |
| 1.68.0 | 1.69.0 | active_track_protocol, branch_manifest_schema, graph_schema, hook_contract, frontmatter_contract | low | true |
| 1.69.0 | 1.70.0 | branch_manifest_schema, frontmatter_contract | low | true |
| 1.70.0 | 1.71.0 | graph_schema, hook_contract | low | true |
| 1.71.0 | 1.72.0 | chain_continuity_bump | trivial | true |
| 1.72.0 | 1.73.0 | lens_output_schema, wave_review_schema, agent_contract | trivial | true |
| 1.73.0 | 1.74.0 | graph_engine_detectors, hook_contract, counter_derivation | low | true |
| 1.74.0 | 1.75.0 | task_schema, impl_review_schema, agent_contract | trivial | true |
| 1.75.0 | 1.76.0 | review_schemas, graph_schema, skill_gates | low | true |
| 1.76.0 | 1.76.1 | chain_continuity_bump | trivial | true |
| 1.76.1 | 1.77.0 | graph_schema, hook_contract, edge_identity | moderate | true |
| 1.77.0 | 1.78.0 | dag_content_schema, gate_schema, reviewer_contract | low | true |
| 1.78.0 | 1.79.0 | metadata_yaml_schema, task_schema, status_surfaces | low | true |
| 1.79.0 | 1.80.0 | slice_spec_schema, task_schema, adr_template, gate_schemas | low | true |
| 1.80.0 | 1.81.0 | canonize_body_reconciliation, anchor_write_validation, core_arbitration, review_schemas | low | true |
| 1.81.0 | 1.82.0 | chain_continuity_bump | trivial | true |
| 1.82.0 | 1.83.0 | chain_continuity_bump | trivial | true |
| 1.83.0 | 1.84.0 | graph_schema_version, edge_status_semantics, sqlite_ddl | moderate | false |
| 1.84.0 | 1.85.0 | engine_behavior, frontmatter_dialects, delivery_key, new_detectors | low | true |
| 1.85.0 | 1.86.0 | image_catalog_contract, editorial_assets, root_gitattributes | low | true |
| 1.86.0 | 1.87.0 | chain_continuity_bump | trivial | true |
| 1.87.0 | 1.88.0 | agent_invocation_boundary, track_aware_backlink, devops_pregate_mechanism | low | true |
| 1.88.0 | 1.89.0 | graph_schema_version, drift_content_floor, canonize_chain | moderate | false |
| 1.89.0 | 1.90.0 | graph_schema_version, maintained_by, partial_canonization, coreignore | moderate | false |
| 1.90.0 | 1.91.0 | substrate_ceiling_approaching, growth/iteration_log_path, file_kind required fields | low | false |
| 1.91.0 | 1.92.0 | superseded terminal, history/unblocked, injections/deviations, premise_refuted, brain_staleness | low | true |
| 1.92.0 | 1.93.0 | ancoras dod-/ac-, definition_of_done estruturado, test_cases, execution, test_fidelity_gap | low | true |
| 1.93.0 | 1.94.0 | partially_applicable, related_lenses vs matriz, foresight state, DECISION_AXES_INDEX | low | true |
| 1.94.0 | 1.95.0 | graph_schema 1.11, root_agents_md_stale, incremental.missing, stale persistente, manual_edge_type_unknown | moderate | true |
| 1.95.0 | 1.96.0 | generate_video.py, video_intent mecanizado, media no image-demand, poster obrigatorio | low | false |
| 1.96.0 | 1.97.0 | produtor ac/dod, prefixo pelo campo, metadata de finding projetada, finding_ref na identidade, architecture_adr_ref | moderate | true |
| 1.97.0 | 1.98.0 | graph_schema 1.12, closes_findings/finding_closed_by, action_state, residual_risks, EMPTY_EXTRACTION_INVARIANT | moderate | true |
| 1.98.0 | 1.99.0 | not_applicable/exceeds_catalog no DAG, append_log, passo 8.5 completo, passo 9.6, derive_dag lint, Onda 0 com DAG | moderate | true |
| 1.99.0 | 1.100.0 | APPLICABILITY_VOCABULARY, axis_scale, inaplicabilidade somada, requires_surface, decision_phase, archetype_fit | moderate | true |
| 1.100.0 | 1.101.0 | gate-stack passo 4.5 bloqueante, fronteira nos 7 que decidem, decidido_por, enforced_by somado, /wave-review phase-2, phase_2 12+3, leitura de conjunto coeso, LENS_ROSTER | moderate | true |
| 1.101.0 | 1.102.0 | declared_exclusions, NEGATIVE_SCOPE_PROTOCOL, absence_checked_against, modo verify, rodada datada do foresight, ingested_from, foresight_measures com produtor | moderate | true |
| 1.102.0 | 1.103.0 | linhagem entre rodadas (supersedes_scope), written_by/reconciled_by, core_drift_summary, content_touched, --restamp, deferred_descent, theme_count_mismatch, iteration_log_behind_version, fragmento P19 sem header, *_untagged no motor | moderate | true |
| 1.103.0 | 1.104.0 | /task executa o que escreve, EIXO pela forma, result_attribution, proposition_kind, governed_by, reviews-impl acionado, rebuild no fecho, carteiro do deferred_work, template roadmap, --batch-noop, ACK no hook, P17 isenta task/qa-report | moderate | true |
| 1.104.0 | 1.105.0 | inconclusive no enum, kind gate_test/sweep, not_measured[]/claims_refuted[], attestation_kind differential, constitutive_property, schema_version derivado, total_entries com leitor | moderate | true |
| 1.105.0 | 1.106.0 | plano em ondas 0-5, metade de re-execucao (versao/escopo/insumo), absence_claim_contradicted, round_scope_uncovered, formula por escopo, dimensao de divida no sdd | moderate | true |
| 1.106.0 | 1.107.0 | normalizacao dos literais nulos no parser, SCHEMA_FIXTURE_INVARIANT, Categoria AF (schema_null_without_fixture), vocabulario fechado ganha a linhagem, 4 protocolos no mapa | moderate | true |
| 1.107.0 | 1.108.0 | theme_count_mismatch sobre declared_artifact_count (87% -> silencio), isencao transitiva do apendice, run-id resolvivel, severidade do drift por magnitude, MAX canonico intra-artefato, DETECTOR_COMPARISON_INVARIANT | moderate | true |
| 1.108.0 | 1.109.0 | leitor tolerante das 9 formas, gate de rollback deixa de falhar aberto, faixa ativa normalizada (18/18), migration_type, colapso de cadeias regenerativas, arvore no passo 1 com -uall, fronteira no migrate-project | low | true |
| 1.109.0 | 1.110.0 | root_agents_md_stale compara diretorio (74% de falso a zero), frontmatter_not_at_position_zero, evolution_ledger_gap, arestas de recorte de entrega | moderate | false |
| 1.110.0 | 1.111.0 | VERIFICATION_CONTRACT, no_baseline como causa propria, bump de schema do grafo 1.12 -> 1.13, tema recem-canonizado deixa de aparecer movido | moderate | false |
| 1.111.0 | 1.112.0 | a maquina declarada no plano e na task (5 campos aditivos + 5 findings) | moderate | false |
| 1.112.0 | 1.113.0 | falsifier por criterio de aceite, never_green_when, absence_guard (5 campos + 4 findings) | moderate | false |
| 1.113.0 | 1.114.0 | inconclusive na soma do qa-report, dod_item_status, spec-review findings[].status, classe harness | moderate | false |
| 1.114.0 | 1.115.0 | transversal_bindings.anchor_to[] produz aresta, familia harness_refs, bump de schema do grafo 1.13 -> 1.14 | moderate | false |
| 1.115.0 | 1.116.0 | a fatia IRMA como entrada do /plan (9 campos aditivos + 7 findings) | moderate | false |
| 1.116.0 | 1.117.0 | severidade de defasagem DERIVADA da magnitude, amostra declarada por SLO, composed_budgets | moderate | false |
| 1.117.0 | 1.118.0 | isencao de teto para 3 tipos de relatorio, as 4 secoes do qa-report com presenca explicita | low | true |
| 1.118.0 | 1.119.0 | subsystem como lista, convencao de id conferida, 6 findings novos (fecha o trem 6) | moderate | false |
| 1.119.0 | 1.120.0 | seis correcoes de motor (duas formas de YAML lidas, fonte sem arquivo, target_block_undeclared, taxonomia de warning bidirecional, integridade de artefato no Stop hook, stale em dias) + guard do metadata.yaml + omitted_fields + cadeia por glob + SELF_VERIFICATION_INVARIANT; bump de schema do grafo 1.14 -> 1.15 | moderate | false |
| 1.120.0 | 1.121.0 | residual_risks[] ganha produtor (date-gated), owner_phase viaja na aresta, impl_review_ref, irmaos de ausencia nas dimensoes de gate, Categoria AG --orphan-fields, PRODUCER_BEFORE_CONSUMER_INVARIANT; bump de schema do grafo 1.15 -> 1.16 | moderate | false |
| 1.121.0 | 1.122.0 | proveniencia da afirmacao de ausencia (comando/data/universo), refresh re-executa antes de acrescentar, synthesis_count_drift opt-in por marca, VERIFICATION_CONTRACT §10 (afirmacao vs ocorrencia) e §11 (scan_surface), ABSENCE_CLAIM_PROTOCOL + DERIVED_COUNTER_INVARIANT | moderate | false |
| 1.122.0 | 1.123.0 | verbo --reemit com evidencia por achado, closure_kind, decidido x materializado, estado extinct, premise_ceased + reason_for_revision como enum, supersedes EMITIDO por secao + modeling_lens_revision, sibling_of na promocao, REOPENING_VOCABULARY_PROTOCOL | moderate | false |
| 1.123.0 | 1.124.0 | contrato de instrumento (janela, universo, superficie, capacidade de errar): reproducible/range_from, instrument_as_run, tres estados de saida, scope_declared x scope_measured, contra-teste do discriminador, executions[] sob qualquer attestation_kind, CI como instrumento; proibicao sintatica do fallback com peso de red_proven | moderate | false |
| 1.124.0 | 1.125.0 | codigo como substrato: gate de baseline pre-mutacao com skipped no DoD, 6 findings (ratifica output, afrouxado, forja de construtor, typecheck que exclui testes, fixture_shape_drift, constante duplicada), behavioral_claims[], liveness_beyond_process, scope_verified_against, known_facts x hypotheses com REFUTED, merge_gate_ref, evidence_exists_off_canonical_path | moderate | false |
| 1.125.0 | 1.126.0 | grandezas (SLO por regime, degenerate_at, headroom, derived_from, subsumed_by, falsifier_signature, external_dependency_scale, estado do recurso exclusivo, reds[] com what_it_taught, owner_class), SECTION_EXTENSION_INVARIANT + fragment_axis/cohesive_unit/carried_from + ancora validada na escrita, cascata pelas DUAS vias + design_affected[] + design_premise_staleness + premissas de estrutura + primary_input + content_divergence_index + spec_ref nu + frescor por hash (fecha o trem 7) | moderate | false |
| 1.126.0 | 1.127.0 | ontologia do projeto: core/ontology/ (registro de termos com is_not[], palavras nuas proibidas, contratos de chave), registro MULTI-ESCRITOR pelos produtores, visao de produto PUBLICA a linguagem ubiqua, regra da elevacao no ingest, ubiquitous_language_drift ganha referente upstream, ONTOLOGY_PROTOCOL | moderate | false |
| 1.127.0 | 1.128.0 | protocolo de reconhecimento (R0): _recon.md com universe_size, checklist livre por alvo, expands_into em 2a passada, waived/extinct com razao; retrofit em solution-design e component-orchestration (modos recon/run/status, um alvo por rodada); escrita ubiqua consumindo core/ontology/ | moderate | false |
| 1.128.0 | 1.129.0 | Competitive Benchmarking: /benchmark (recon/expand/run/synthesize) + benchmark-method + benchmark-writer + schema; PRIMEIRA capacidade a declarar WebSearch/WebFetch; concorrentes nomeados na 2a passada e POR ALVO; disciplina de fonte (source_url + observed_at + confidence) e afirmacao de ausencia com denominador + contra-teste; veredito table_stakes/differentiator/parity_sufficient/trap/whitespace | low | true |
| 1.129.0 | 1.130.0 | Stack & Infrastructure Strategy: /stack-strategy (recon/run/synthesize) + method + writer + schema; slots de decisao ancorados na exigencia; matriz de trade-off sem coroar vencedor; PREMISSA NOMEADA + falsificador em toda recomendacao (liga a premise_ceased da v1.123.0); postura de migracao com seams_required; consumo como entrada PRIMARIA no architecture-gate e no stack-gate (stack_strategy_canonical_not_consulted, high) | moderate | true |
| 1.130.0 | 1.131.0 | Launch & Evolution Strategy: /launch-strategy (recon/run/synthesize) + method + writer + schema; _launch-map.md com increments[] (ordem com dependencia, nunca data), seams[] (adapter/extension_point/schema_slot/event_contract/flag/boundary, com beneficiario nomeado e cost_if_absent) e deferred_capabilities[] (com no_seam_reason obrigatorio quando sem seam); sintese com 2-3 propostas e human-gate; nao-vinculante COM DENTES via deferred_capability_without_seam + seam_unbuilt_in_launch (wave-review) e seam_promised_not_specified + launch_increment_drift (spec-review) | moderate | true |
| 1.131.0 | 1.132.0 | Distillation Protocol (estende o R0: D1 metodo de enumeracao declarado com contra-cheque por outro eixo, D2 leitura integral sem inferencia por rotulo, D3 classificacao fechada ortogonal a checklist aberta, D4 ordem por dependencia com 5 principios de precedencia, D5 auditoria por amostragem + adjudicacao por calibracao, D6 verificacao adversarial com contexto fresco) + LENS_RELATION_MATRIX.md derivada dos 32 schemas via /derive-dag matrix (43 das 75 arestas divergiam entre os dois lados; reciprocidade agora bloqueia) + passo 5.bis no decision-axes-gate | moderate | true |
| 1.132.0 | 1.133.0 | Wave Distillation: /wave-distill (distill/gate/substrate/verdict) + method + wave-distiller + schema + 9 intake-profiles no MODELING_PORTAL/waves/; inventario de alvos por onda com DUAS passadas de eixos diferentes e classificacao fechada; substrato nao-decisorio por alvo com contrato de CHAVES entre lentes; veredito adversarial de contexto fresco; passo 4-bis nos 32 agentes de lente; coverage_gaps do wave-reviewer reescrito com Rota A (inventario como universe_source) e Rota B (legado, com a ausencia DECLARADA); _dag.md ganha o segundo denominador | moderate | true |
| 1.133.0 | 1.134.0 | Readiness com denominador declarado: registro de dimensoes por escopo (dimension_id + peso + fonte + elegivel-quando) DENTRO do SKILL.md, porque um denominador que cada projeto reescreve nao e denominador; tres contagens; regra do divisor (not_applicable sai, elegivel-nao-avaliada FICA e conta zero); entrada graph-first (reverse_index responde 'alguem consome?', outra pergunta que 'o arquivo existe?'); modos distill/run/verdict com core/readiness/ (pointed_from_briefing false PERMANENTE, 2o tema nao-canonizavel apos design-system) + readiness-distiller + schema | low | true |
| 1.134.0 | 1.135.0 | Completeness Audit adota o R0: a varredura de unidades ja existia no passo 2 e nunca era materializada, e gaps_count contava o que se achou e nao o que se deveria olhar (sem denominador, gaps vazio e indistinguivel de varredura que nao rodou); modos recon/run/status; o human-gate sai de DEPOIS da producao para ANTES; catalogo de kind reusa as 6 classes de gap ja existentes; enumeracao deterministic por headings quando o alvo e estruturado; already_covered separa 'nao auditou' de 'ja auditado' | low | true |
| 1.135.0 | 1.136.0 | Harness ganha R0 real (era a unica da familia transversal sem denominador algum — o universo dela e DESCOBERTO, nao catalogado, e enrich --agent=X deixava o resto invisivel; a matriz de 9 dimensoes sempre teve denominador das DIMENSOES, nunca dos AGENTES) + System-planes ganha estado de execucao por plane (o denominador de catalogo ja estava certo e nao foi tocado) + applicability_status entra nos DOIS agentes que so o tinham no schema (medido 1/0 em cada) + catalog_domains_unaccounted sai da prosa e vira detector com formula e contraprova (medido: 1 ocorrencia no repo inteiro) | moderate | true |
| 1.136.0 | 1.137.0 | Harness: fecha o R0 que a v1.136.0 declarou e nao produziu (a skill oferecia recon, o schema especificava o artefato, e nenhum agente sabia produzi-lo — PRODUCER_BEFORE_CONSUMER cometido na release que fechava duas dividas do mesmo tipo); registra o contra-cheque de dois eixos que o passo 4 JA FAZIA; e estreia o VEREDITO ADVERSARIAL de contexto fresco, que a familia transversal inteira nao tinha. Sem estagio de substrato: o enrich ja e ele | low | true |
| 1.137.0 | 1.138.0 | Delivery Decomposition: o momento que a v1.119.0 NOMEOU e nunca construiu (delivery_map[] tinha ZERO produtores; o gate nao era citado nem pelo sdd-slice nem pelo /spec; a doutrina morava no /task, duas fases depois). /decompose (distill/gate/substrate/verdict/add) + method + delivery-distiller + schema; enumeracao DETERMINISTICA porque as lentes ja declaram ids fechados; 5 criterios de fronteira com racional obrigatorio; task_flag_matrix POR UNIDADE. Fiacao: /spec bloqueia fatia fora do mapa (com add que REGISTRA), sdd-slice le o escopo em vez de inferir, coverage_gaps do spec-reviewer ganha Rota A/B, sdd_progress ganha deliveries_expected (o /status sugeria go-live sobre o proprio numerador) | moderate | true |
| 1.138.0 | 1.139.0 | Destilacao por fatia nos DOIS momentos: A (no /spec, universo = as units que o mapa atribuiu a fatia — slice_unit_unaddressed high, porque a unidade foi decidida no gate e ignora-la em silencio desfaz decisao humana) e B (antes do /plan, universo = os ids fechados da spec contra as arestas covers/tested_by que o grafo ja materializa — medido ZERO arestas #ac-* e #dod-* em tres grafos de 7099/3952/4138 arestas: as familias existiam no schema e nunca eram emitidas, e a aresta que nao nasce valid nem broken SOME). Mais: pipeline_coverage deixa de contar o proprio conjunto, e corrige a contradicao do /plan que mandava += 1 num contador derivado desde a v1.34.0 | low | true |
| 1.139.0 | 1.140.0 | O canal da decisao TRANSVERSAL de lente: havia dois canais e so um funcionava — o ADR carrega id em todo hop, o eixo de DAG parava na lente porque a spec ancora uma SECAO e a secao nao carrega o axis_id (medido: axis_id com ZERO ocorrencias em toda a camada SDD). TRANSVERSAL_DECISION_PROTOCOL + bloco §2.6 transversal_decisions[] no lens-output-schema + passo 6-bis nos 32 agentes de lente + familia decision_refs + EdgeType decision_ref + sub-bloco lens_decisions (mapa NOMEADO, porque a unica sub-estrutura em lista nunca produziu aresta) + 7a linha do §4.3 com user_surface + 7o bullet do §5.12. Colateral: o catalogo de EdgeType vivia em 3 lugares a mao e o edge-schema estava 3 atras do motor | moderate | true |
| 1.140.0 | 1.141.0 | A medicao da decisao transversal: transversal_decision_index derivado das DUAS pontas (a lente declara num bloco, a spec cita noutro) com as tres contagens e o uncited NOMEADO; transversal_decision_uncited (medium, NAO bloqueante). O denominador e o conjunto DECLARADO transversal, nunca o catalogo de 1.546 eixos — um detector sobre o catalogo dispararia em quase todo o corpus, e ruido ensina a ser ignorado. Nao bloqueia porque ID ausente != decisao perdida: 6 de 12 amostrados tinham a substancia e so o id faltando | low | true |
| 1.141.0 | 1.142.0 | Seis correcoes de motor medidas: (1) scanner de severidade por AST — o regex via 21 de 40 e a guarda passava por DUAS, e a orfa revelada (schema_version_upgrade) so dispara DURANTE migracao; (2) comentario YAML deixa de ser lido como secao — 40 de 43 avisos high vinham dai, e em 9 de 24 arquivos a cura prescrita nao existia; (3) escalar dobrado vira aviso + 5 chaves orfas no zero-extraction; (4) a projecao e stream de DOIS documentos e o LOADER estava errado — dois falsos high por rodada desde a v1.120.0 —, mais a guarda no --apply; (5) revises: sozinho passa a emitir derived_from (revisao ADITIVA saia do grafo com zero arestas, e o campo e obrigatorio); (6) empirical[] ganha o tratamento que a docstring prometia e o lift de lente emite decision_ref em vez de empirical_anchor | moderate | true |
| 1.142.0 | 1.143.0 | Os invariantes-irmaos e a divida de bump: (1) check_bump_targets.py — o BUMP_PROTOCOL declara 16 alvos e o version-marker-audit so audita os que carregam STRING; medido no proprio repo, C9 ficou 18 releases atras e C12 oito, e o autor era o modo de falha; contraprova historica confirma que ele teria pego; (2) irmao de RUNTIME do PRODUCER_BEFORE_CONSUMER — adapter construido, testado e injetado por ninguem, com alcancabilidade a partir de raiz de execucao como sinal correto; (3) frontmatter_key_unrecognized DERIVADO dos schemas (a lista a mao dava 562 ocorrencias em 90 artefatos; derivada da zero); (4) INSTRUMENT_CONTRACT §6-bis — continue-on-error dentro do needs de gate obrigatorio; (5) paridade entre schemas irmaos | moderate | true |
| 1.143.0 | 1.144.0 | A superficie ganha estrada: medido em 26 fatias, 16 de 19 que construiram tela nao ancoraram lente de superficie e 80% dos arquivos de tela vieram delas, com a lente de experiencia ancorada por UMA fatia — a unica que nao constroi tela; o mecanismo e de canal (os eixos que atravessam ou sao necessarios para compilar ou tem linha de lift no §4.3, e a tela nao tinha nenhum dos dois), e as duas rotas de deteccao existentes eram circular (a deteccao ERA a ancora) e opt-in; (1) frontend_required — a quarta flag, de superficie e nao de validacao, com false explicito, no slice-spec E no delivery-cut (paridade entre irmaos); (2) terceira rota estrutural no frontend_profile + rota 2 de deteccao no sdd-slice §4.2, no molde da regra 17 do content_profile; (3) surface_lens_unanchored (high) — o irmao ESTRUTURAL do canal declarativo, cujo antecedente e um booleano que toda spec declara; (4) frontend_profile.anchor_to[] passa a produzir aresta (o R1 sobrevivendo no campo vizinho ao que foi curado); (5) surface_coverage_index com denominador declarado e universe_source null em vez de zero falso; (6) transversal_decision_uncited entra no enum onde vivia so num comentario | additive | true |
| 1.144.0 | 1.145.0 | As sete promessas sem produtor: cruzado todo finding nomeado em _core/ contra schemas e agentes, 9 orfaos em 84 e SEIS eram meus — cinco nascidos na v1.143.0, cuja finalidade declarada era fechar essa mesma classe; cada um ganha schema + produtor + consumidor na mesma release, sem remover promessa nenhuma: (1) runtime_reachability no task-schema + sdd-planner + impl-reviewer §3.25 (um port SEM adapter falha alto; um port COM adapter que ninguem injeta nao falha em lugar nenhum, e o sinal correto e alcancabilidade a partir de raiz de execucao); (2) §6-bis do INSTRUMENT_CONTRACT no impl-devops + impl-reviewer §3.26 (gate_needs_soft_job critical: alguem olha, o relatorio e verde, e o verde autoriza o merge); (3) sampling_audit com adjudicacao por calibracao no wave-distillation-schema + wave-distiller (um auditor com criterio diferente reprova tudo, e tudo reprovado e indistinguivel de inventario ruim); (4) decision_anchored_in_lens no portal-review-schema + portal-reviewer, regra escrita como bloqueante desde a v1.87.0 sem finding em enum nenhum. Diagnostico corrigido: dois dos nove vivem so em catalogo historico de classes removidas de proposito (v1.18.0, v1.35.0) e implementa-los seria detector sobre universo vazio | additive | true |
| 1.145.0 | 1.146.0 | O detector no caminho onde ele roda: a mesma classe tres vezes na mesma cadeia — o --orphan-findings (v1.65.0) e o --orphan-fields (v1.121.0) pegariam as seis promessas sem produtor da v1.143.0 e sao instrucao de skill que ninguem invocou; o check_bump_targets.py, criado na v1.143.0 PARA a divida do autor, aparecia no CHANGELOG e na migracao e nao no BUMP_PROTOCOL §6; e as seis promessas nasceram na release que existia para fechar essa classe. check_promised_definitions.py cruza os 83 findings nomeados em _core/ contra schemas e produtores (incl. hooks/), com contraprova historica 7 na v1.143.0, 2 na v1.142.0 e calado agora; tres decisoes de discriminacao medidas (snake_case nu daria 144 falsos orfaos; hooks/ e produtor de primeira classe; isencao historica calculada ANTES de olhar produtor, porque a prosa que documentava a isencao a apagava); fixed: o detector se lia como o proprio produtor. Corolario novo: um detector que existe e nao esta no caminho onde rodaria e uma promessa de automacao, nao uma automacao | chain_continuity_bump | true |
| 1.146.0 | 1.147.0 | A suite de Branding — a marca FORA do produto: o guarda-chuva de design misturava tres objetos distintos (a marca fora do produto, a marca dentro dele, e o que e escrito) e esta release desmembra o primeiro; core/art-direction/ NAO se move, porque ele E a direcao de experiencia e quatro coisas dependem dele (a aresta do frontend_profile da v1.144.0, o design_canonical_divergence, o structural_skeleton dos wireframes e as Lentes 5/6/7/31) — a direcao INSTITUCIONAL e nova e vive dentro do tema core/brand/; (1) 7 skills publicas + 5 metodos: /branding, /brand-voice, /brand-direction, /brand-composition, /image-direction, /brandbook, /offer-design; (2) 2 agentes: brand-art-director e offer-designer (com pesquisa web); (3) o B4 vira TRES LOCKS porque a tipografia e a decisao mais cara de reverter e a mais dificil de julgar embrulhada com outras cinco, e o B7 materializa a voz em EIXOS COM POSICAO E RAZAO (adjetivo nao dirige) com a fronteira model-facing declarada; (4) portal ganha ART_DIRECTION_CANON (a anatomia de um documento de direcao) e a familia composition-archetypes com 6 lentes, indo de 6 para 7 familias; (5) /offer-design carrega o teste da informacao completa e NUNCA materializa o numero do preco; (6) fixed: o mapa de escritores do motor e mantido a mao e nao tinha detector — 6 topicos reportados como manual na v1.103.0 e 6 OUTRA VEZ na v1.146.0, com membros novos; os sete entram e a classe ganha guarda (bo) cruzando duas coisas estruturadas | additive | true |
| 1.147.0 | 1.148.0 | A suite de UI/UX — a marca DENTRO do produto: a segunda das tres suites, cuidando da superficie que RESPONDE (estado, tempo, toque) em vez da peca parada; (1) camada L0-bis no art-direction, uma vez por projeto, com os doze eixos da direcao de experiencia e os padroes de craft — o art-direction estava decidindo DENTRO de cada page doc coisas que valem para o produto inteiro, e o resultado e duas telas validando formulario de jeitos diferentes porque foram escritas em semanas diferentes; (2) /interaction-inventory fecha o DENOMINADOR que a v1.144.0 deixou aberto ao fechar o gate (16 de 19 fatias que construiram tela sem lente de superficie, 80% dos arquivos de tela vindos delas, e a tela de login que diz 'confira sua caixa de entrada' quando o DNS nao resolveu) — erros enumerados POR CAUSA, com rede indisponivel e servidor inalcancavel como entradas DISTINTAS, e o passo de consumo instruido na Lente 5 para o finding nao cobrar lente nunca mandada ler; (3) /ui-libraries separa investigar de decidir, com fonte datada porque manutencao envelhece, UMA recomendacao e nunca um menu, non_binding_upstream fixo e exclusao de finding declarada; (4) portal ganha MOTION_VOCABULARY e INTERFACE_CRAFT_CANON e segue SEM uma unica lib nomeada — os valores concretos foram para o animation-implementation-protocol; (5) escada de formato web que degrada declarando | additive | true |
| 1.148.0 | 1.149.0 | A suite de Content — tudo que e escrito: a terceira das tres suites, movendo O MOMENTO em que o texto nasce; o content-writing-protocol nunca foi o problema (a taxonomia, a disciplina de substancia e o human-gate no legal estao certos) — o problema era QUANDO ele roda, porque texto escrito na implementacao e escrito por quem estava implementando naquela tarde, com o contexto da task e nao o do produto; (1) core/content/ com inventario sob gate que SEMEIA o content_surface_inventory da Lente 29, mais notificacoes, e-mails, produtos, legal, SEO, help e onboarding; (2) ROTA-0 ADITIVA no content-writing-protocol — a implementacao materializa quando o corpus cobre a peca, e todas as rotas anteriores permanecem intactas; (3) F2/F3 excluidos por declaracao (model-facing nao carrega voz e depende de contrato que so existe no impl-time — escreve-los antes seria escrever contra um contrato que nao existe); (4) corpus legal escrito por inteiro com duas salvaguardas: pre_modeling_draft enquanto as Lentes 20/28 nao fecham, reconciliacao obrigatoria depois, e human-gate + disclaimer juridico NAS DUAS PASSADAS — o plugin rascunha, nunca publica; (5) o feedback-loop: divergencia da modelagem ou da implementacao volta ao core, porque corpus nao consultado e pior que nenhum, ja que parece cobertura | additive | true |

> **Nota (v1.39.0):** a migracao `v1.38.0-to-v1.39.0` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) apesar do bump MINOR — a release corrige a descoberta de comandos no Codex (novo handler `skillsAsSkillsAndPrompts` em `engine/providers/codex-home.js`, que emite `.codex/prompts/<name>.md` para as skills invocaveis — superficie do menu `/`) e no Antigravity (`engine/frontmatter.js` injeta `name:` nas skills que nao carregam, corrigindo 51 skills escondidas como `<plugin>:SKILL`), espelhando global-plugins v2.3.1+v2.3.2. Adiciona guard `projection-drift` (name Antigravity) ao `compliance.js` e pre-wipe de `prompts` no driver. Mudanca 100% plugin-side de projecao (`scope: provider_install`); Claude/OpenCode byte-identicos; nenhum substrato materializado muda. Instalacoes existentes devem reprojetar/reinstalar para ganhar `.codex/prompts/` + `name:` no Antigravity. A migracao so preserva a continuidade da cadeia.

> **Nota (v1.30.0):** as versoes v1.29.1–v1.29.4 foram fixes plugin-side de projecao (sem migracao de projeto materializado); a cadeia salta de v1.29.0 para v1.29.4 como ponto de partida da migracao de namespacing. A migracao `v1.29.4-to-v1.30.0` tem `scope: provider_install` / `affects_materialized_projects: false` — muda o **layout do dotfolder instalado** (OpenCode/Codex), nao o Brain do projeto. Aplicavel via os passos no proprio arquivo de migracao (ou `/migrate-project`, que a reconhece como cadeia pendente quando `metadata.yaml#plugin_version < 1.30.0`).

> **Nota (v1.31.0):** as versoes v1.30.1–v1.30.2 foram fixes plugin-side de projecao (owner-prefix OpenCode, tools-como-objeto) sem migracao; a cadeia salta de v1.30.0 para v1.30.2 como ponto de partida. A migracao `v1.30.2-to-v1.31.0` tem `scope: provider_install` / `affects_materialized_projects: false` e e **aditiva** (`breaking_changes: false`, `auto_applicable: true`) — adiciona o provenance stamp (`install-state.json`) no bundle de provider e formaliza a fronteira de excecao dos underscores semanticos (`_core/NAMESPACING_EXCEPTION_PROTOCOL.md`). NAO renomeia nem move nenhum path funcional. Claude Code nao afetado.

> **Nota (v1.32.0):** a migracao `v1.31.0-to-v1.32.0` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) — a release adiciona a capacidade Council (materializa `core/{request-slug}/` so sob demanda), remove `model:` so da FONTE do plugin (a projecao ja o omitia) e enriquece doutrina canonica (harness + Portal Lente 21) lida em runtime. Nenhum substrato materializado muda; a migracao so preserva a continuidade da cadeia.

> **Nota (v1.34.0):** a migracao `v1.33.0-to-v1.34.0` **AFETA projetos materializados** (`affects_materialized_projects: true`, `complexity: complex`, `auto_applicable: false` — exige human-gate). Migra o grafo do Brain de YAML mantido a mao para um **indice SQLite derivado** (`{slug}-brain/_graph/brain.db`, um por projeto, versionado): gera o `.db` do frontmatter atual, re-projeta `edges.yaml`/`index.yaml` enxutos, enxuga o `AGENTS.md` do Brain (remove historia append-only — vai para a tabela `snapshots` do `.db` + git), deriva `metadata.yaml#sdd_progress` (fim do drift de contadores) e migra `_graph/history/*.yaml` para o `.db`. Adiciona `.gitattributes` (`*.db binary`). Os ~50 consumidores graph-first NAO mudam (continuam lendo os YAMLs projetados). Rollback total via git commit de backup. Ver o arquivo da migracao para Steps/Detection/Rollback/Verification completos.

> **Nota (v1.35.1):** a migracao `v1.35.0-to-v1.35.1` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) — patch de coerencia pos-auditoria: fix da ordem da Lente 32 na Onda 8 (`8,18,26,30,32`, alinhando 13 fontes canonicas; DAG regenerado via `/derive-dag`), sweep de linguagem "sincronia bidirecional"→"derivacao" (30 axis-cross + 2 docs) e stragglers doc do v1.34.0 (GUIDE/brain-trend/brain-map). Tudo `_core/`/tooling do plugin lido em runtime; nenhum substrato materializado muda. A migracao so preserva a continuidade da cadeia.

> **Nota (v1.37.0):** a migracao `v1.36.0-to-v1.37.0` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) apesar do bump MINOR — adiciona a capacidade transversal opt-in **Product Vision** (skill `/product-vision` + agente `product-vision-writer` + skill protocolar `product-vision-narrative`), que materializa um documento de visao de produto ponta a ponta em `core/product-vision/` (modelo freeform, sem schema dedicado) recomendado como primeira etapa antes do `briefing-ingest`, destilavel via `/canonize`. Tambem completa o README com agentes/skills que faltavam (`briefing-council`, `dag-derive`, `/derive-dag`). Auto-descoberto (agents/ e skills/ globbed); nenhum contrato de projeto materializado muda; a migracao so preserva a continuidade da cadeia.

> **Nota (v1.38.0):** a migracao `v1.37.0-to-v1.38.0` **afeta projetos materializados de forma COSMETICA** (`affects_materialized_projects: true`, `complexity: moderate`, `auto_applicable: false`). Extrai o nucleo mecanico do `/brain-map rebuild` para o script stdlib deterministico `hooks/brain_rebuild.py` (padrao `derive_dag.py`). O schema do `.db` e das projecoes permanece **1.3** (v1.34.0) — e mudanca de *gerador*, nao de *dados*. No primeiro `/brain-map rebuild` pos-upgrade, o emitter deterministico re-normaliza a **formatacao** de `edges.yaml`/`index.yaml` (ordenacao/quoting); o conteudo semantico e identico e os ~50 consumidores graph-first nao mudam. O diff cosmetico deve ser commitado. Rollback total via git revert (o `.db` e sempre reconstruivel dos `.md`). Ver o arquivo da migracao para Steps/Verification/Rollback.

> **Nota (v1.36.0):** a migracao `v1.35.1-to-v1.36.0` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) apesar do bump MINOR — adiciona **Antigravity (AGY CLI) como quarto provider** (registry + `engine/providers/antigravity-home.js` + target `antigravity` no frontmatter + generator `antigravity:plugin-json` + `targets[]` em `modules.json` + `providers/antigravity/` + driver) e o Council no README. A projecao de Claude/OpenCode/Codex e inalterada; o novo `.antigravity/` e alvo adicional opt-in por install. Nenhum contrato de projeto materializado muda; a migracao so preserva a continuidade da cadeia.

> **Nota (v1.35.0):** a migracao `v1.34.0-to-v1.35.0` e `chain_continuity_bump` (bump-only, `affects_materialized_projects: false`) — a release realiza a **derivacao total Portal → DAG** (fecha na raiz a 5a superficie de desync do plugin): o `_core/DECISION_AXES_BY_LENS.md` passa a ser artefato 100% DERIVADO dos 32 `axis-cross.md` do Portal (principio "no reverse writes"), gerado por `/derive-dag` (`hooks/derive_dag.py`), nunca editado a mao. Adiciona o contrato `_core/DAG_DERIVATION_CONTRACT.md`, o agente `dag-derive` + skill `/derive-dag`, e reescreve `PROTOCOLO_SINCRONIA_BIDIRECIONAL_PORTAL_DAG.md` in-place para protocolo de derivacao (categoria O do coherence-check = verificacao unica `dag_not_derived`). Conteudo antes DAG-only absorvido no Portal (coluna `Nota` L32/L21, reordenacao L21, correcao de drift L8, higiene L24). Tudo em `_core/` do plugin — doutrina lida em runtime; nenhum substrato materializado muda. A migracao so preserva a continuidade da cadeia.

## Ponto de partida formal: v1.0.0

A primeira versao publica considerada como "metadata.yaml minimamente valido segundo o schema canonico atual" e **v1.0.0**. Projetos cujo `metadata.yaml#plugin_version` esteja ausente, vazio, ou aponte para uma versao **pre-1.0.0** sao tratados pelo `/migrate-project` como se estivessem em v1.0.0 — e a cadeia de migracoes prossegue normalmente a partir desse ponto.

- Razao: pre-1.0.0 era fase de prototipagem do plugin sem contrato congelado de schema. Nao ha caminho determinista de migracao a partir desses metadados (estruturas variam release a release).
- Comportamento canonico: `/migrate-project` detecta `plugin_version` faltante/pre-1.0 e emite warning antes de aplicar a primeira migracao registrada cuja `from_version >= 1.0.0`. O operador confirma o starting point assumido.
- Para projetos que precisam genuinamente preservar metadata pre-1.0.0 sem conversao (raro, geralmente em auditoria forense), use `/migrate-project --from-version 1.0.0` para forcar o starting point e evitar warnings repetidos.

## Versoes pulaveis (sem migracao necessaria)

Releases que apenas adicionaram capacidades novas sem mudar contratos canonicos sao pulaveis no caminho de migracao. Quando ausente do indice, e porque a release nao afeta projetos materializados:

- 1.0.0 -> 1.0.x — patches de bug, sem afetar projetos.
- 1.1.0 -> 1.1.x — adicao de skills sem mudar metadata/schema.
- 1.2.0 -> 1.2.3 — fragmentacao reflexiva de `_core/` (afeta apenas o plugin, nao projetos materializados).
- 1.3.0 -> 1.3.1 — fechamento operacional do heartbeat (extensao de hook + secao em agentes); ajustes em template/agent/schema do `metadata.yaml#applications` (ja declarado obrigatorio em v1.2.0+, agora aplicado pelo template). Sem mudanca de schema canonico — projetos novos seguem o template atualizado; projetos materializados sem `applications` sao bloqueados pelo lente B/C com mensagem instrutiva (regra 21 do schema), nao por migracao automatica. **NOTA (v1.3.2):** apos auditoria, identificou-se que projetos materializados em v1.3.0 nao tem `_graph/.session-heartbeat.yaml` no `.gitignore` — gerada migracao retroativa `v1.3.0-to-v1.3.1.md` para corrigir, declarada como trivial e auto_applicable.
- 1.0.0 -> 1.0.x — patches de bug, sem afetar projetos (sem migracao registrada).
- 1.1.0 -> 1.1.x — adicao de skills sem mudar metadata/schema (sem migracao registrada).
- 1.2.0 -> 1.2.3 — fragmentacao reflexiva de `_core/` (afeta apenas o plugin, nao projetos materializados; sem migracao registrada).

**Politica de continuidade da cadeia (v1.5.0+):** mesmo quando uma release e plugin-interna (sem mutacao obrigatoria em projetos materializados), uma migracao **bump-only** (`triggers: [chain_continuity_bump]`, `estimated_duration: 0 minutos`) e gerada para preservar continuidade da cadeia. Sem isto, projetos materializados na versao anterior ficam orfaos: o filtro estritamente monotonico de `/migrate-project` (`from_version >= current && from_version < target`) so encontra cadeia continua quando todas as transicoes adjacentes tem entrada.

- 1.3.1 -> 1.3.2 — release patch de foresight cirurgico (12 fechamentos de gaps operacionais G1-G12 da auditoria v1.3.1). Fechamentos sao puramente plugin-internos. Migracao registrada como `chain_continuity_bump` (bump-only) — preserva cadeia para projetos materializados em v1.3.1.
- 1.4.0 -> 1.4.1 — release patch de fechamento de 3 contratos canonicos pendentes. Capacidades passam a respeitar contratos ja declarados em `_core/`. Sem schema novo. Migracao registrada como `chain_continuity_bump` (bump-only) — preserva cadeia para projetos materializados em v1.4.0.

## Regra de unicidade da cadeia

Cada par (`from_version`, `to_version`) deve ter **uma e apenas uma** entrada em `migrations/`. Tentativa de gerar `v{X}-to-v{Y}.md` quando o par ja existe falha o `/self-improve` etapa 2.5 com erro `migration_pair_collision`. Para revisar uma migracao ja registrada, edite o arquivo existente — NUNCA crie variantes (`v{X}-to-v{Y}-fix.md`, `v{X}-to-v{Y}-v2.md`).

## Politica de geracao

Toda mudanca proposta pelo `/self-improve` que afete `affects_materialized_projects: true` em `materialized_impact` exige:
1. Geracao de arquivo `migrations/v{from}-to-v{to}.md` antes da implementacao.
2. Atualizacao desta tabela.
3. Human-gate explicito reconhecendo que projetos materializados precisarao rodar `/migrate-project`.

## O indice e um CONTRA-CHEQUE, nao a fonte (v1.120.0+)

> **A cadeia resolve pelo `glob` dos arquivos `migrations/v*.md`; esta tabela e o
> segundo numero contra o qual conferir.**

Ate a v1.119.0 a `§2.3` do `/migrate-project` mandava *"ler `migrations/README.md`
e filtrar"* — isto e, a cadeia resolvia por um **artefato derivavel mantido a
mao**. Medido no proprio plugin: **136 arquivos e 126 linhas de indice**, com a
ultima entrada em `1.108 -> 1.109`. Um projeto em 1.109.0 migrando para 1.119.0
recebia `chain[]` **vazia** e o texto de nada-a-migrar — e o operador que seguia
a instrucao carimbava a versao nova sobre artefatos nunca migrados, **incluindo
dois bumps de schema do grafo**.

O modo de falha e assimetrico por construcao: toda release que acrescenta um
arquivo e esquece a linha abre uma janela em que **qualquer projeto que atravesse
aquela faixa e pulado em silencio**, e o risco cresce com a distancia entre a
versao do projeto e a do plugin — atinge com mais forca exatamente os projetos
que ficaram mais tempo sem migrar.

Duas curas, e nenhuma custa:

1. **Resolver por `glob`** e usar o indice como contra-cheque, reportando a
   divergencia (`EMPTY_EXTRACTION_INVARIANT` aplicado a propria cadeia: uma
   cadeia vazia com arquivos no disco nao e "nada a migrar", e "eu nao li").
2. **Auditar a igualdade** — `count(migrations/v*.md) == count(linhas do indice)`,
   que e a Categoria T do `/plugin-coherence-check` (`--migration-index-audit`,
   findings `migration_file_orphan` e `migration_index_orphan`). O detector
   existia desde a v1.25.0; o que faltava era o **consumidor** usar a fonte
   confiavel e o gate de release rodar a auditoria.

## Politica de execucao

- `/migrate-project` (sem flags) lista cadeia pendente, exige human-gate em duas etapas para cada migracao.
- `/migrate-project --dry-run` reporta cadeia sem aplicar.
- `/migrate-project --from-version X.Y.Z` ignora `metadata.yaml#plugin_version` e usa o argumento como ponto de partida (cenario raro: metadata corrompido).
- Migracoes idempotentes — rodar duas vezes nao quebra projeto.
- Falha em uma migracao para a cadeia. `metadata.yaml#last_successful_migration` registra ultimo estado bem-sucedido para retomada.

## Referencias

- Schema canonico: `schemas/plugin/migration-impact-schema.md`
- Skill: `skills/migrate-project/SKILL.md`
- Agente: `agents/transversal/migrate-project.md`
- Self-improve etapa 2.5: `agents/transversal/self-improve.md`
