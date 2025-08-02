from pm4py.algo.conformance.tokenreplay import algorithm as token_replay

def check_conformance(event_log, net, im, fm):
    try:
        replayed_traces = token_replay.apply(event_log, net, im, fm)

        total_traces = len(replayed_traces)
        perfect_fit = sum(1 for trace in replayed_traces if trace["trace_fitness"] == 1.0)
        avg_fitness = sum(trace["trace_fitness"] for trace in replayed_traces) / total_traces if total_traces > 0 else 0.0

        return {
            "total_traces": total_traces,
            "perfect_fit_traces": perfect_fit,
            "percentage_perfect_fit": round(100 * perfect_fit / total_traces, 2),
            "average_trace_fitness": round(avg_fitness, 4)
        }

    except Exception as e:
        raise ValueError(f"Conformance checking failed: {str(e)}")
