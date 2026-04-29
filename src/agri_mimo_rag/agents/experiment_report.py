from __future__ import annotations

from datetime import date


def build_experiment_report(
    *,
    crop: str,
    objective: str,
    treatments: list[str],
    observations: list[str],
    site: str = "field site not specified",
    report_date: date | None = None,
) -> str:
    rendered_date = (report_date or date.today()).isoformat()
    treatments_block = "\n".join(f"- {item}" for item in treatments)
    observations_block = "\n".join(f"- {item}" for item in observations)
    next_steps = _infer_next_steps(observations)

    return f"""# {crop.title()} Experiment Report

Date: {rendered_date}
Site: {site}

## Objective
{objective}

## Treatments
{treatments_block}

## Observations
{observations_block}

## Preliminary Interpretation
The current observations suggest that the tested management choices changed the crop response. This draft should be reviewed with raw measurements, weather records, and local agronomic thresholds before final conclusions are made.

## Next Steps
{next_steps}
""".strip()


def _infer_next_steps(observations: list[str]) -> str:
    joined = " ".join(observations).lower()
    steps = [
        "- Attach raw plot-level measurements and calculate treatment means.",
        "- Compare results with local soil test values and weather records.",
    ]
    if "nitrogen" in joined or "n " in joined:
        steps.append("- Check leaf color, lodging, and grain protein before changing nitrogen recommendations.")
    if "disease" in joined or "lesion" in joined or "blast" in joined:
        steps.append("- Confirm disease observations with field scouting notes and resistant variety records.")
    if "yield" in joined:
        steps.append("- Run a simple statistical comparison before reporting yield advantage.")
    return "\n".join(steps)
