#!/bin/bash
# Run from this directory with the research dependencies installed.
set -euo pipefail
if [[ $# -lt 3 || $# -gt 4 || ( -n ${4:-} && $4 != --offline ) ]]; then
    echo 'Usage: ./run.sh OUT CACHE PLUMB [--offline]' >&2
    exit 2
fi
out=$1
cache=$2
binary=$3
jobs=${JOBS:-2}
stage=${STAGE:-all}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
export PLUMB_STD=${PLUMB_STD:-"$(cd ../../../../plumb/std && pwd)"}
export PLUMB_STD_DATA_DIR="$PLUMB_STD"
base=(--out "$out" --cache "$cache" --std "$PLUMB_STD")
offline=("${base[@]}" --offline)
native=(--binary "$binary" --jobs "$jobs")
export RATIO_OUT="$out" RATIO_CACHE="$cache"
if [[ ${4:-} == --offline ]]; then export PLUMB_OFFLINE=1; fi
native_cases() {
    local mode
    for mode in '' --reserved --supplement --radial; do
        if [[ $stage != selected ]]; then
            python checks.py "${offline[@]}" "${native[@]}" --scratch "$out/proofs" ${mode:+"$mode"} --replay
        fi
        python checks.py "${offline[@]}" "${native[@]}" --scratch "$root" ${mode:+"$mode"} --selected --replay
    done
}
prove() {
    local script=$1 folder=$2
    shift 2
    python "$script.py" "${offline[@]}" --binary "$binary" --scratch "$root/$folder" "$@"
}
algebra() {
    prove finite_proof finite "$@" || return 1
    prove curved_proof curved "$@" || return 1
    prove transition_proof transition "$@" || return 1
    prove ratio_proof bounds "$@" || return 1
    prove scalar_proof canonical "$@" || return 1
    prove field_proof field "$@" || return 1
    prove family_proof boxes "$@" || return 1
    prove bend_proof bend "$@" || return 1
    prove cover_proof cover "$@" || return 1
    python ray_proof.py "${offline[@]}" "${native[@]}" --scratch "$root/rays" "$@" || return 1
}
peak_proofs() {
    prove cluster_proof clusters "$@" || return 1
    python cluster_proof.py --jobs "$jobs" "${offline[@]}" --binary "$binary" --scratch "$root" --shared "$@"
}
wide_calculations() {
    prove cluster_strict strict --action fit || return 1
    series forest_ratio isotropic common_rate || return 1
    prove survivor_ratio survivors || return 1
    series ratio_boxes joint_audit menu_refit separation remainder || return 1
}
wide_proofs() {
    local subset=
    if [[ $stage == selected ]]; then subset=--selected; fi
    if [[ ${1:-} == --replay ]]; then prove survivor_ratio survivors --replay || return 1; fi
    prove forest_proof forest "$@" || return 1
    prove separation_proof separation "$@" || return 1
    prove cluster_strict strict --action peaks "$@" || return 1
    prove cluster_strict . --jobs "$jobs" --action shared "$@" || return 1
    prove matching_proof matching "$@" || return 1
    prove matching_proof . --shared --jobs "$jobs" "$@" || return 1
    prove menu_verify . --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove menu_peaks . --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
}
gas_measurements() {
    series gas_data gas_names gas_fraction gas_wan gas_pair gas_distance || return 1
}
gas_claims() {
    prove gas_proof gas_catalog "$@" || return 1
    prove gas_profile_proof gas_profile "$@" || return 1
}
redshift_design() {
    series scorecard resolving resolving_refit resolving_joint || return 1
    prove resolving_cone design_box --fit || return 1
    series resolving_simplex resolving_screen resolving_tiles resolving_audit resolving_summary || return 1
}
design_proofs() {
    prove resolving_proof forecast "$@" || return 1
    prove resolving_match_proof imitate "$@" || return 1
    prove resolving_harmonic harmonic "$@" || return 1
    prove resolving_cone design_box "$@" || return 1
}
late_calculations() {
    series published_shapes published_field published_bounds high_pairs high_forest high_variations high_fit || return 1
    prove high_separation high_separation --fit || return 1
    series high_cover menu_summary local_offsets local_sample local_refit local_light local_disks local_repair || return 1
    series pv_data control_fit control_growth control_design local_summary || return 1
    series relic equal_boxes spectra || return 1
    series shear_data shear_score shear_geometry shear_calibration shear_degeneracy projective_margin || return 1
    series projective_pair projective_lenses projective_cost projective_refit projective_drop pair_growth || return 1
    series pair_refit tail_refit pair_regular matter_limit matter_velocity matter_refit || return 1
    gas_measurements || return 1
    series gas_refit gas_motion || return 1
    redshift_design || return 1
    series radial_vectors time_projection time_envelopes radial_network radial_dust || return 1
    series radial_minimax radial_named radial_bounded radial_evaluate || return 1
    series radial_joint radial_extreme radial_scalar radial_training || return 1
    series radial_growth radial_transfer || return 1
    series radial_local radial_local_modes radial_local_test || return 1
    series galaxy_overlap galaxy_windows galaxy_bounds galaxy_projection galaxy_refit || return 1
    series versions_windows versions_peak || return 1
    series window_recovery window_growth growth_intersection growth_adjust regular || return 1
}
late_proofs() {
    local subset=
    if [[ $stage == selected ]]; then subset=--selected; fi
    prove published_proof published "$@" || return 1
    prove high_proof high "$@" || return 1
    prove high_separation high_separation "$@" || return 1
    prove high_verify . --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove menu_verify . --continuation --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove menu_peaks . --continuation --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove local_disk_proof . --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove local_law local_law "$@" || return 1
    prove local_direction local_direction "$@" || return 1
    prove local_verify . --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove local_verify . --controls --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove pv_proof . "$@" || return 1
    prove control_proof triples "$@" || return 1
    prove time_proof ages "$@" || return 1
    prove radial_graph_proof network "$@" || return 1
    prove radial_dust_proof radial_dust "$@" || return 1
    prove radial_fit_proof radial_fit "$@" || return 1
    prove radial_shared_proof radial_shared "$@" || return 1
    prove radial_verify . "$@" || return 1
    prove radial_scalar_proof radial_field "$@" || return 1
    prove radial_field_verify . "$@" || return 1
    prove radial_training_proof radial_cost "$@" || return 1
    prove radial_growth_proof radial_modes "$@" || return 1
    prove radial_transfer_proof radial_wavelengths "$@" || return 1
    prove radial_local_proof local_density "$@" || return 1
    prove radial_phase_proof local_phase "$@" || return 1
    prove galaxy_proof galaxies "$@" || return 1
    prove local_verify . --future --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove pv_proof . --future "$@" || return 1
    prove window_proof recovery "$@" || return 1
    prove growth_proof growth "$@" || return 1
    prove local_verify . --adjust --jobs "$jobs" ${subset:+"$subset"} "$@" || return 1
    prove regular_proof regular "$@" || return 1
    prove mode_proof modes "$@" || return 1
    prove relic_proof relic "$@" || return 1
    prove equal_proof equal "$@" || return 1
    prove spectra_proof targeting "$@" || return 1
    prove shear_proof shear "$@" || return 1
    prove projective_proof projective "$@" || return 1
    prove pair_verify . "$@" || return 1
    prove pair_field_proof pair_field "$@" || return 1
    prove pair_growth_proof pair_growth "$@" || return 1
    prove pair_regular_proof pair_regular "$@" || return 1
    prove matter_proof matter "$@" || return 1
    prove matter_verify . "$@" || return 1
    prove matter_refit_proof matter_refit "$@" || return 1
    gas_claims "$@" || return 1
    prove gas_verify . "$@" || return 1
    design_proofs "$@" || return 1
}
later_proofs() {
    late_proofs "$@" || return 1
    wide_proofs "$@" || return 1
    peak_proofs "$@" || return 1
    prove dependence_proof bands "$@" || return 1
    prove approximation_proof approximation "$@" || return 1
    python grid_proof.py "${offline[@]}" --binary "$binary" --scratch "$root" "$@"
}
root="$out/proofs"
if [[ $stage == diagnostics ]]; then
    binary="$(cd "$(dirname "$binary")" && pwd)/$(basename "$binary")"
    for folder in forest clusters strict kinetic recovery equal shear pair initial gas_profile gas_bound forecast; do
        (
            cd "diagnostics/$folder"
            "$binary" lock --check .
            targets=(*.plumb)
            [[ ${#targets[@]} == 1 ]]
            "$binary" replay proof/receipt.json --target "${targets[0]}" --offline
        )
    done
    exit
fi
if [[ "$stage" == check || "$stage" == selected ]]; then
    if [[ "$stage" == selected ]]; then root="$PWD/native"; fi
    python -m unittest discover -p 'test_*.py'
    native_cases
    algebra --replay
    later_proofs --replay
    python shared_proof.py "${offline[@]}" --binary "$binary" --scratch "$root" --replay
    exit
fi
pids=()
names=()
launch() {
    local tag=$1
    shift
    echo "Starting $tag"
    ( "$@" ) > "$out/logs/$tag.log" 2>&1 &
    pids+=("$!")
    names+=("$tag")
}
finish_group() {
    local i failure=0
    for i in "${!pids[@]}"; do
        if ! wait "${pids[$i]}"; then
            echo "Failed in ${names[$i]}" >&2
            tail -30 "$out/logs/${names[$i]}.log" >&2
            failure=1
        fi
    done
    pids=()
    names=()
    return "$failure"
}
series() {
    local step
    for step in "$@"; do
        echo "Running $step"
        python "$step.py" "${offline[@]}" || return 1
    done
}
compare() {
    python checks.py "${offline[@]}" "${native[@]}" --scratch "$root" "$@" || return 1
    python checks.py "${offline[@]}" "${native[@]}" --scratch "$root" "$@" --selected
}
late_sources() {
    local script
    for script in high_inputs local_inputs pv_inputs figure_inputs spectra_inputs shear_inputs gas_inputs galaxy_inputs versions_inputs; do
        python "$script.py" "${base[@]}" ${4:+"$4"} || return 1
    done
}
if [[ "$stage" == late ]]; then
    if [[ ! -f "$out/menu_refit.csv" || "$out" -ef results ]]; then
        echo 'Use an existing extended output outside results.' >&2
        exit 2
    fi
    late_sources "$@"
    export PLUMB_OFFLINE=1
    late_calculations
    late_proofs
    python parity.py "$out" --inventory
    python display.py "$out"
    python -m unittest discover -p 'test_*.py'
    exit
fi
if [[ "$stage" == extended ]]; then
    if [[ ! -f "$out/cluster_refit.csv" || "$out" -ef results ]]; then
        echo 'Use an existing DR1 output outside results.' >&2
        exit 2
    fi
    export PLUMB_OFFLINE=1
    wide_calculations
    wide_proofs
    exit
fi
if [[ "$stage" == clusters ]]; then
    if [[ ! -f "$out/accommodation.csv" || "$out" -ef results ]]; then
        echo 'Use the output of a previous full run outside results.' >&2
        exit 2
    fi
    python extra_clusters.py "${base[@]}" ${4:+"$4"}
    export PLUMB_OFFLINE=1
    series cluster_peaks cluster_fit cluster_refit cluster_audit
    peak_proofs
    exit
fi
if [[ "$stage" != all && "$stage" != direct && "$stage" != sources && "$stage" != gas && "$stage" != coverage ]]; then
    echo "Unknown STAGE $stage" >&2
    exit 2
fi
if [[ -z "$out" || "$out" -ef results || ( -e "$out" && -n "$(ls -A "$out")" ) ]]; then
    echo 'Choose a new or empty OUT directory outside results.' >&2
    exit 2
fi
if [[ "$stage" == coverage ]]; then
    export PLUMB_OFFLINE=1
    mkdir -p "$out"
    series radial_quick radial_dust
    prove radial_graph_proof network
    prove radial_dust_proof radial_dust
    for key in radial_network radial_breaks radial_paths radial_cycles radial_reach radial_network_checks radial_dust radial_dust_limits radial_dust_drop radial_dust_points radial_dust_weights radial_dust_checks; do
        cmp "results/$key.csv" "$out/$key.csv"
    done
    RATIO_OUT="$out" python -m unittest test_radial_network test_radial_dust
    exit
fi
if [[ "$stage" == gas ]]; then
    # Short conditional replay. Copy the archived histories, including
    # gas_refit. A full run also rebuilds them and checks all 61 restrictions.
    mkdir -p "$out/fits"
    for key in control_fit fits/absent_rulers_des fits/absent_rulers_des_step high_fit local_refit local_repair matter_refit menu_refit projective_pair gas_refit; do
        cp "results/$key.csv" "$out/$key.csv"
    done
    python gas_inputs.py "${base[@]}" ${4:+"$4"}
    export PLUMB_OFFLINE=1
    gas_measurements
    series gas_motion
    gas_claims
    for file in "$out"/gas_*.csv; do
        cmp "$file" "results/$(basename "$file")"
    done
    exit
fi
if [[ "$stage" == direct ]]; then
    python direct.py "${base[@]}" ${4:+"$4"}
    exit
fi
mkdir -p "$out/logs"
python acquire.py "${base[@]}" ${4:+"$4"}
python extra_clusters.py "${base[@]}" ${4:+"$4"}
late_sources "$@"
if [[ "$stage" == sources ]]; then exit; fi
export PLUMB_OFFLINE=1
for panel in des des_step; do
    launch "$panel" python joint.py "${offline[@]}" --sample "$panel"
done
launch observed series direct unionsn envelopes lightcone marginals
launch extraction series windows tracers
launch release series supplement
launch calibration series acceleration sn_calibration depth curved
launch peak_extraction series cluster_peaks
finish_group

launch native compare
launch selection python selection.py "${offline[@]}" --jobs "$jobs"
launch shapes series allknots joint_shape anisotropy finite
launch distance series candle_rates carbon lenses secants lens_planes
launch predictions series predictions alternatives witnesses design
launch other series transients ideal fluxes peaks
launch holdbacks series reserve tomography turnover rescue radial_refit
launch families series bend family cover common
finish_group

launch matter series contest completion
launch inferred series chain_test influence quintic_field
launch simulation series leverage
launch challenges compare --reserved
launch radial compare --radial
launch older series heritage
launch dependence series dependence
launch refits series legacy_refit
finish_group

launch survey series cross_survey ruler_profile
launch constrained series accommodate
launch recovered compare --supplement
launch certificates algebra
launch windows series approximation windows_design
launch grids python grid_proof.py "${offline[@]}" --binary "$binary" --scratch "$root"
launch bounds prove dependence_proof bands
finish_group
launch peak_refits series cluster_fit cluster_refit cluster_audit
launch shared python shared_proof.py "${offline[@]}" --binary "$binary" --scratch "$root"
prove approximation_proof approximation
finish_group
launch peak_algebra prove cluster_proof clusters
launch peak_check python cluster_proof.py --jobs "$jobs" --shared "${offline[@]}" --binary "$binary" --scratch "$root"
launch extensions wide_calculations
series decisions atlas
finish_group
wide_proofs
late_calculations
late_proofs
python parity.py "$out" --inventory
python display.py "$out"
python -m unittest discover -p 'test_*.py'
