#!/bin/bash
# Run from this directory in the pinned Python environment.
set -euo pipefail
if [ "$#" -lt 3 ] || [ "$#" -gt 4 ] || { [ "${4:-}" != "" ] && [ "${4:-}" != --offline ]; }; then
    echo 'Usage: ./run.sh OUT CACHE PLUMB [--offline]' >&2
    exit 2
fi
dest=$1
cache=$2
binary=$3
jobs=${JOBS:-4}
stage=${STAGE:-all}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
export PLUMB_STD=${PLUMB_STD:-"$(cd ../../../../plumb/std && pwd)"}
export EXPANSION_OUT="$dest" EXPANSION_CACHE="$cache"
base=(--cache "$cache" --std "$PLUMB_STD" --out "$dest")
native=(--binary "$binary" --jobs "$jobs")
if [ "$dest" -ef results ] && [ "$stage" != check ]; then
    echo 'The tracked results are for replay. Choose a fresh OUT for generation.' >&2
    exit 2
fi
case "$stage" in
    all|base)
        if [ -e "$dest" ] && [ -n "$(ls -A "$dest")" ]; then
            echo 'Choose a new or empty OUT directory.' >&2
            exit 2
        fi
        ;;
    simulations|audits|check) test -s "$dest/summary.csv" ;;
    *) echo "Unknown STAGE: $stage" >&2; exit 2 ;;
esac
if [ "${4:-}" = --offline ]; then export PLUMB_OFFLINE=1; fi
if [ "$stage" = all ] || [ "$stage" = base ]; then
    "$binary" data fetch std.astronomy.ladder.megamaser_2020 std.cosmology.expansion.dovekie \
        std.cosmology.lss.boss_dr12 std.cosmology.lss.eboss_dr16_elg std.cosmology.lss.eboss_dr16_lya \
        std.cosmology.lss.eboss_dr16_qso std.cosmology.lss.growth std.cosmology.lss.sixdf_2011_bao \
        std.cosmology.time_delays
    python fetch.py "${base[@]}" ${4:+"$4"}
    for step in search validation refit shape direction bounds brackets candles calibration surveys \
        sensitivity stacks replace_clocks physics convex growth instability external slopes disk_refit \
        forecasts siren indistinguishable monotone radial populations distinguish certificate \
        wang pooled mass injection finite_clock triples age_shape; do
        echo "Running $step"
        python "$step.py" "${base[@]}" --offline
    done
    python inventory.py "${base[@]}" --offline --binary "$binary"
    python triple_audit.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/curvature"
    python age_proof.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/envelopes"
    python resolution.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/resolution"
    python leverage.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/leverage"
    python population_audit.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/population"
    python archive.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/native"
fi
if [ "$stage" = all ] || [ "$stage" = simulations ]; then
    python nulls.py "${base[@]}" --offline --jobs "$jobs"
    python monotone_nulls.py "${base[@]}" --offline --jobs "$jobs"
fi
if [ "$stage" = all ] || [ "$stage" = audits ]; then
    python audits.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/menu"
    python monotone_audits.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/monotone"
    python monotone_audits.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/offset" --offset
    python transfer.py "${base[@]}" --offline
    python age_match.py "${base[@]}" --offline
    python sampling.py "${base[@]}" --offline
    python sampling_caps.py "${base[@]}" --offline
    python sampling_proof.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/support"
    python sampling_pair.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/interpolation"
    python age_native.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/matches"
    python age_disks.py "${base[@]}" --offline
    python disk_bound.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/limit"
    python disk_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/masers"
    python neighbours.py "${base[@]}" --offline
    python nested.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/scalar"
    python eboss.py "${base[@]}" --offline
    python recovery.py "${base[@]}" --offline
    python exclusions.py "${base[@]}" --offline --binary "$binary" --scratch "$dest/boxes"
    python dr16_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/dr16"
    python dr16_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/repaired" --recovered
    python clock_review.py "${base[@]}" --offline "${native[@]}" --scratch "$dest/review"
    python reliability.py "${base[@]}" --offline
fi
if [ "$stage" = all ] || [ "$stage" = check ]; then
    receipts="$dest"
    if [ "$dest" -ef results ]; then receipts=.; fi
    python resolution.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/resolution" --replay
    python leverage.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/leverage" --replay
    python population_audit.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/population" --replay
    python archive.py "${base[@]}" --offline "${native[@]}" --scratch "$receipts/native" --replay
    python clock_review.py "${base[@]}" --offline "${native[@]}" --scratch "$receipts/review" --selected --replay
    python dr16_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$receipts/dr16" --selected --replay
    python dr16_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$receipts/repaired" --recovered --selected --replay
    python exclusions.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/boxes" --replay
    python nested.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/scalar" --replay
    python triple_audit.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/curvature" --replay
    python age_proof.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/envelopes" --replay
    python age_native.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/matches" --replay
    python sampling_proof.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/support" --replay
    python sampling_pair.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/interpolation" --replay
    python disk_bound.py "${base[@]}" --offline --binary "$binary" --scratch "$receipts/limit" --replay
    python disk_audit.py "${base[@]}" --offline "${native[@]}" --scratch "$receipts/masers" --selected --replay
    python -m unittest test_search test_results test_population test_leverage test_review test_transfer test_triples test_age_shape test_age_match test_age_disks test_sampling
fi
