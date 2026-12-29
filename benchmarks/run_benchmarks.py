"""Print the audit tables for skillmonitor-lab (abstract numbers only)."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from skillmonitor_lab import core


def main():
    print("== Relative gains vs progressive disclosure ==")
    for name, gain in (("Qwen3.5-9B", core.REL_GAIN_QWEN),
                       ("DeepSeek-V4-Flash", core.REL_GAIN_DEEPSEEK)):
        print(f"{name}: +{float(gain) * 100:.1f}% relative; baseline ceiling "
              f"{float(core.baseline_ceiling(gain)):.2f}%")
        for base in (30, 50, 70):
            pp = core.pp_from_relative(Fraction(base), gain)
            print(f"  toy baseline {base}% -> +{float(pp):.2f} points")
    print(f"gain ratio Qwen/DeepSeek = {float(core.gain_ratio()):.4f}x")

    print("\n== Macro-average over 4 benchmarks (toy reading) ==")
    for name, gain in (("Qwen3.5-9B", core.REL_GAIN_QWEN),
                       ("DeepSeek-V4-Flash", core.REL_GAIN_DEEPSEEK)):
        total = core.macro_total_if_averaged(gain)
        print(f"{name}: per-benchmark relative gains would sum to "
              f"{float(total):.1f} points (one benchmark could carry all)")

    print("\n== Matched-cost comparison (Qwen only, other baseline) ==")
    k_lo, k_hi = core.remaining(core.TOKEN_SAVING)
    t_lo, t_hi = core.remaining(core.TIME_SAVING)
    print(f"tokens remaining {float(k_lo) * 100:.0f}-{float(k_hi) * 100:.0f}%, "
          f"time remaining {float(t_lo) * 100:.0f}-{float(t_hi) * 100:.0f}%, "
          f"completion +{float(core.PP_GAIN_MATCHED):.2f} points")
    lo, hi = core.time_per_token_bounds()
    print(f"time per token vs baseline in [{float(lo) * 100:.1f}%, "
          f"{float(hi) * 100:.1f}%] (pairing of range ends unstated)")
    for base in (30, 50):
        lo, hi = core.completion_per_token_factor(Fraction(base))
        print(f"toy baseline {base}%: completion/token x{float(lo):.3f}"
              f"-x{float(hi):.3f}")

    print("\n== Monitor / judge overhead ==")
    print(f"monitor 0.6B = {core.monitor_share_of_agent()} of the 9B agent "
          f"({float(core.monitor_share_of_agent()) * 100:.2f}% of parameters), "
          "called every step; LLM judge size/cost unstated")

    print("\n== Precision / coincidence ==")
    lo, hi = core.rounding_interval(Fraction(470, 100), 2)
    print(f"+4.70 points rounds from [{float(lo):.3f}, {float(hi):.3f}); "
          "+9.4% from [9.35, 9.45)")
    print(f"+9.4% relative equals +4.70 points exactly at a "
          f"{float(core.coincidence_baseline()):.0f}% baseline, but the two "
          "numbers use different baselines")


if __name__ == "__main__":
    main()
