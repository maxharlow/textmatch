from typing import Optional
import numpy
import polars

from ..typings import PolarsDataframe, Alert

def expectation_maximisation(
        observations: numpy.ndarray,
        max_iterations: int = 25,
        tolerance: float = 1e-6) -> tuple[numpy.ndarray, numpy.ndarray, float, bool]:
    n_features = observations.shape[1]
    m = numpy.full(n_features, 0.9)
    u = numpy.full(n_features, 0.1)
    λ = 0.05
    converged = False
    for _ in range(max_iterations):
        # e-step: posterior probability P(match | observation)
        log_match_probability = numpy.log(λ) + (
            observations * numpy.log(m) + (1 - observations) * numpy.log(1 - m)
        ).sum(axis=1)
        log_mismatch_probability = numpy.log(1 - λ) + (
            observations * numpy.log(u) + (1 - observations) * numpy.log(1 - u)
        ).sum(axis=1)
        max_log = numpy.maximum(log_match_probability, log_mismatch_probability)
        weights = numpy.exp(log_match_probability - max_log) / (
            numpy.exp(log_match_probability - max_log) + numpy.exp(log_mismatch_probability - max_log)
        )
        # m-step: re-estimate parameters
        λ_new = float(weights.mean())
        m_new = (weights[:, None] * observations).sum(axis=0) / weights.sum()
        u_new = ((1 - weights)[:, None] * observations).sum(axis=0) / (1 - weights).sum()
        # clamp to avoid log(0)
        m_new = numpy.clip(m_new, 0.001, 0.999)
        u_new = numpy.clip(u_new, 0.001, 0.999)
        converged = (
            bool(numpy.all(numpy.abs(m_new - m) < tolerance))
            and bool(numpy.all(numpy.abs(u_new - u) < tolerance))
            and abs(λ_new - λ) < tolerance
        )
        m, u, λ = m_new, u_new, λ_new
        if converged: break
    return m, u, λ, converged

def match_probabilities(
        agreements: numpy.ndarray,
        m: numpy.ndarray,
        u: numpy.ndarray,
        λ: float) -> numpy.ndarray:
    log_prior = numpy.log2(λ / (1 - λ))
    weight_agree = numpy.log2(m / u)
    weight_disagree = numpy.log2((1 - m) / (1 - u))
    weight_total = log_prior + (agreements * weight_agree + (1 - agreements) * weight_disagree).sum(axis=1)
    return 1.0 / (1.0 + 2.0 ** (-weight_total))

def combine(
        pairs: PolarsDataframe,
        field_degrees: list[str],
        block_degree: str,
        alert: Optional[Alert]) -> PolarsDataframe:
    # agreements: a binary grid (pairs x fields) of whether each field similarity passed 0.9
    agreements = (pairs.select(field_degrees).to_numpy() >= 0.9).astype(numpy.float64)
    # use Bernoulli expectation maximisation to separate pairs into likely matches and non-matches to estimate m, u, and λ
    # m: probability a field agrees given a true match
    # u: probability a field agrees by coincidence given a non-match
    # λ: overall proportion of pairs that are true matches
    m, u, λ, converged = expectation_maximisation(agreements)
    if alert:
        if len(agreements) < 100:
            alert('Too few pairs to estimate Fellegi-Sunter weights reliably', importance='warning')
        if not converged:
            alert('Fellegi-Sunter did not converge, match probabilities may be unreliable', importance='warning')
    # add up evidence scores across fields to estimate how likely each pair is to match
    probabilities = match_probabilities(agreements, m, u, λ)
    return pairs.with_columns(
        polars.Series(block_degree, probabilities, dtype=polars.Float32)
    )
