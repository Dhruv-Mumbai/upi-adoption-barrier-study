#!/usr/bin/env python3
"""Quantitative Analysis & Statistical Testing: UPI Adoption & UX Friction Study (N = 60).

Author: Dhruv Chhaganlal Shah (Project Lead, 5-Member Community Research Team)
Region: Mumbai Metropolitan Region (Badlapur, Thane, Kalyan, Ghatkopar, Ambernath, Dombivli)
Description: Loads the anonymized 60-respondent UPI field survey dataset, computes
cohort-wise adoption and UX friction rates, runs Chi-Square hypothesis tests with
Cramer's V effect sizes, and exports a high-resolution comparison chart.
"""

import math
import pandas as pd
import matplotlib.pyplot as plt


COHORT_ORDER = [
    "18-25",
    "26-40",
    "41-59",
    "60+ (Senior Citizen)",
]

COHORT_SHORT_LABELS = [
    "18-25\n(Youth)",
    "26-40\n(Working Adults)",
    "41-59\n(Middle-Aged)",
    "60+\n(Senior Citizens)",
]


def compute_chi2_2x2(a: int, b: int, c: int, d: int) -> tuple[float, float, float]:
    """Computes Pearson Chi-Square (df=1), two-tailed p-value, and Cramer's V."""
    n = a + b + c + d
    chi2 = n * ((a * d - b * c) ** 2) / ((a + b) * (c + d) * (a + c) * (b + d))
    p_val = math.erfc(math.sqrt(chi2 / 2.0))
    cramers_v = math.sqrt(chi2 / n)
    return chi2, p_val, cramers_v


def run_analysis(csv_path: str = "upi_adoption_community_survey_60.csv") -> None:
    # keep_default_na=False preserves literal "None" category values instead of converting to NaN
    df = pd.read_csv(csv_path, keep_default_na=False)
    df["is_independent"] = df["adoption_status"].isin(["Active Daily User", "Regular User"])
    df["has_friction"] = df["primary_friction_barrier"] != "None"
    df["high_security_concern"] = df["security_concern_level"] == "High"

    print("=" * 78)
    print("1. COHORT-WISE UPI ADOPTION & UX FRICTION SUMMARY (N = 60)")
    print("=" * 78)
    cohort_summary = (
        df.groupby("age_cohort")
        .agg(
            Sample_Size=("respondent_id", "count"),
            Independent_Users=("is_independent", "sum"),
            Independent_Adoption_Pct=("is_independent", lambda s: round(s.mean() * 100, 1)),
            Friction_Users=("has_friction", "sum"),
            Friction_Incidence_Pct=("has_friction", lambda s: round(s.mean() * 100, 1)),
            High_Security_Concern_Pct=("high_security_concern", lambda s: round(s.mean() * 100, 1)),
        )
        .reindex(COHORT_ORDER)
        .reset_index()
    )
    print(cohort_summary.to_string(index=False))

    print("\n" + "=" * 78)
    print("2. PRIMARY UX & SECURITY BARRIERS BREAKDOWN")
    print("=" * 78)
    barriers = (
        df.groupby("primary_friction_barrier")
        .agg(
            Count=("respondent_id", "count"),
            Senior_60_Plus=("age_cohort", lambda s: int((s == "60+ (Senior Citizen)").sum())),
        )
        .sort_values("Count", ascending=False)
        .reset_index()
    )
    barriers["Share (%)"] = (barriers["Count"] / len(df) * 100).round(1)
    print(barriers[["primary_friction_barrier", "Count", "Share (%)", "Senior_60_Plus"]].to_string(index=False))

    print("\n" + "=" * 78)
    print("3. PREFERRED UPI APP & ONBOARDING INTERVENTION SUMMARY")
    print("=" * 78)
    print("Preferred UPI App:")
    app_counts = df["preferred_upi_app"].value_counts().reset_index()
    app_counts.columns = ["App", "Count"]
    app_counts["Share (%)"] = (app_counts["Count"] / len(df) * 100).round(1)
    print(app_counts.to_string(index=False))

    print("\nField Onboarding Intervention:")
    int_counts = df["field_onboarding_intervention"].value_counts().reset_index()
    int_counts.columns = ["Intervention", "Count"]
    int_counts["Share (%)"] = (int_counts["Count"] / len(df) * 100).round(1)
    print(int_counts.to_string(index=False))

    print("\n" + "=" * 78)
    print("4. HYPOTHESIS TESTING & EFFECT SIZES (SENIORS 60+ VS. NON-SENIORS <60)")
    print("=" * 78)
    seniors = df[df["age_cohort"] == "60+ (Senior Citizen)"]
    non_seniors = df[df["age_cohort"] != "60+ (Senior Citizen)"]

    # Test 1: Independent UPI Adoption (Seniors vs Non-Seniors)
    a1 = int(seniors["is_independent"].sum())
    b1 = len(seniors) - a1
    c1 = int(non_seniors["is_independent"].sum())
    d1 = len(non_seniors) - c1
    chi2_adopt, p_adopt, v_adopt = compute_chi2_2x2(a1, b1, c1, d1)
    print(
        f"1. Independent UPI Adoption (Seniors {a1/len(seniors)*100:.1f}% vs. Non-Seniors {c1/len(non_seniors)*100:.1f}%):"
    )
    print(f"   Chi-Square (df=1) = {chi2_adopt:.2f}, p-value = {p_adopt:.6f}, Cramer's V = {v_adopt:.2f}")

    # Test 2: UX/Security Friction Incidence (Seniors vs Non-Seniors)
    a2 = int(seniors["has_friction"].sum())
    b2 = len(seniors) - a2
    c2 = int(non_seniors["has_friction"].sum())
    d2 = len(non_seniors) - c2
    chi2_fric, p_fric, v_fric = compute_chi2_2x2(a2, b2, c2, d2)
    print(
        f"2. Friction Incidence (Seniors {a2/len(seniors)*100:.1f}% vs. Non-Seniors {c2/len(non_seniors)*100:.1f}%):"
    )
    print(f"   Chi-Square (df=1) = {chi2_fric:.2f}, p-value = {p_fric:.6f}, Cramer's V = {v_fric:.2f}")

    # Test 3: High Security Concern (41+ vs. Under 41)
    older = df[df["age_cohort"].isin(["41-59", "60+ (Senior Citizen)"])]
    younger = df[df["age_cohort"].isin(["18-25", "26-40"])]
    a3 = int(older["high_security_concern"].sum())
    b3 = len(older) - a3
    c3 = int(younger["high_security_concern"].sum())
    d3 = len(younger) - c3
    chi2_sec, p_sec, v_sec = compute_chi2_2x2(a3, b3, c3, d3)
    print(
        f"3. High Security Concern (Age 41+ {a3/len(older)*100:.1f}% vs. Age 18-40 {c3/len(younger)*100:.1f}%):"
    )
    print(f"   Chi-Square (df=1) = {chi2_sec:.2f}, p-value = {p_sec:.6f}, Cramer's V = {v_sec:.2f}")

    # Generate side-by-side bar chart comparing Independent Adoption vs Friction Incidence
    fig, ax = plt.subplots(figsize=(9, 5.0), dpi=150)
    x = range(len(COHORT_ORDER))
    width = 0.36

    bars1 = ax.bar(
        [i - width / 2 for i in x],
        cohort_summary["Independent_Adoption_Pct"],
        width=width,
        label="Independent UPI Adoption (%)",
        color="#0F2942",
    )
    bars2 = ax.bar(
        [i + width / 2 for i in x],
        cohort_summary["Friction_Incidence_Pct"],
        width=width,
        label="UX / Security Friction Incidence (%)",
        color="#1D4ED8",
    )

    ax.set_title(
        "MMR UPI Adoption & Friction Audit (N = 60): Independent Adoption vs. Friction by Age",
        fontsize=11.5,
        fontweight="bold",
        pad=14,
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels(COHORT_SHORT_LABELS, fontsize=10, fontweight="bold")
    ax.set_ylabel("Percentage of Respondents (%)", fontsize=10)
    ax.set_ylim(0, 114)
    ax.legend(frameon=False, fontsize=9.5, loc="upper center", ncol=2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.yaxis.grid(True, linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    for bar in list(bars1) + list(bars2):
        height = bar.get_height()
        ax.annotate(
            f"{height:.1f}%",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig("upi_adoption_cohort_comparison.png", dpi=150)
    print("\nSaved chart to: upi_adoption_cohort_comparison.png")


if __name__ == "__main__":
    run_analysis()