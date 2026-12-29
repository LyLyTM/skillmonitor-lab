"""Exact-arithmetic audit of the SkillMonitor abstract (arXiv:2612.44826).

Abstract-only: this module does not reimplement SkillMonitor, the 0.6B
cross-encoder monitor, the LLM judge, or any benchmark.  Reported decimals
are treated as exact Fractions unless a function explicitly models rounding
or a clearly-labelled toy scenario.
"""
from fractions import Fraction

MONITOR_B = Fraction(6, 10)            # 0.6B cross-encoder monitor
QWEN_B = Fraction(9)                   # Qwen3.5-9B agent
BENCHMARKS = ("AppWorld", "GAIA", "BFCL-V3", "tau2-bench")
REL_GAIN_QWEN = Fraction(94, 1000)     # +9.4% relative vs progressive disclosure
REL_GAIN_DEEPSEEK = Fraction(31, 1000)  # +3.1% relative, same baseline
TOKEN_SAVING = (Fraction(22, 100), Fraction(35, 100))   # 22-35% fewer tokens
TIME_SAVING = (Fraction(48, 100), Fraction(59, 100))    # 48-59% less time
PP_GAIN_MATCHED = Fraction(470, 100)   # +4.70 percentage points, other baseline


def monitor_share_of_agent() -> Fraction:
    """Monitor parameters as a fraction of the 9B agent's."""
    return MONITOR_B / QWEN_B


def gain_ratio() -> Fraction:
    """Qwen relative gain divided by DeepSeek relative gain."""
    return REL_GAIN_QWEN / REL_GAIN_DEEPSEEK


def baseline_ceiling(rel_gain: Fraction) -> Fraction:
    """Highest baseline completion (%) compatible with a relative gain.

    Completion cannot exceed 100%, so baseline <= 100 / (1 + gain).
    """
    return Fraction(100) / (1 + rel_gain)


def pp_from_relative(baseline_pct: Fraction, rel_gain: Fraction) -> Fraction:
    """Toy: percentage-point gain implied by a relative gain at a baseline."""
    return baseline_pct * rel_gain


def remaining(saving_range) -> tuple:
    """Remaining fraction range (low, high) for a saving range."""
    lo, hi = saving_range
    return (1 - hi, 1 - lo)


def time_per_token_bounds() -> tuple:
    """Bounds on time-per-token vs baseline, pairing of ranges unknown.

    Remaining time is 41-52% and remaining tokens 65-78%; the abstract
    does not say which end of one range pairs with which end of the
    other, so the ratio can lie anywhere in [41/78, 52/65].
    """
    t_lo, t_hi = remaining(TIME_SAVING)
    k_lo, k_hi = remaining(TOKEN_SAVING)
    return (t_lo / k_hi, t_hi / k_lo)


def completion_per_token_factor(baseline_pct: Fraction) -> tuple:
    """Toy: completion-per-token multiplier range at a toy baseline.

    Completion rises by PP_GAIN_MATCHED points while tokens fall to
    65-78% of the dynamic-injection baseline.
    """
    completion_ratio = (baseline_pct + PP_GAIN_MATCHED) / baseline_pct
    k_lo, k_hi = remaining(TOKEN_SAVING)
    return (completion_ratio / k_hi, completion_ratio / k_lo)


def macro_total_if_averaged(rel_gain: Fraction) -> Fraction:
    """Toy: if the macro number averages per-benchmark relative gains,
    the four gains sum to this many relative points."""
    return rel_gain * 100 * len(BENCHMARKS)


def rounding_interval(value: Fraction, decimals: int) -> tuple:
    """Interval of true values that round to `value` at `decimals` places."""
    half = Fraction(1, 2 * 10 ** decimals)
    return (value - half, value + half)


def saving_range_width(saving_range) -> Fraction:
    lo, hi = saving_range
    return hi - lo


def saving_range_ratio(saving_range) -> Fraction:
    lo, hi = saving_range
    return hi / lo


def coincidence_baseline() -> Fraction:
    """Baseline at which +9.4% relative would equal exactly +4.70 points.

    The two numbers use different baselines (progressive disclosure vs a
    dynamic experience-injection baseline), so this is a numerical
    coincidence check, not an identity the abstract supports.
    """
    return PP_GAIN_MATCHED / REL_GAIN_QWEN
