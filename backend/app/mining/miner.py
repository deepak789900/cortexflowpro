import io
import os
import uuid
import base64
import pandas as pd
import tempfile

from app.conformance.conformance_checker import check_conformance
from pm4py.objects.log.util import dataframe_utils
from pm4py.objects.conversion.log import converter as log_converter
from pm4py.statistics.traces.generic.log import case_statistics
from pm4py.algo.filtering.log.attributes import attributes_filter

# Mining algorithms
from pm4py.algo.discovery.alpha import algorithm as alpha_miner
from pm4py.algo.discovery.heuristics import algorithm as heuristics_miner
from pm4py.algo.discovery.inductive import algorithm as inductive_miner

# Visualization
from pm4py.visualization.petri_net import visualizer as pn_visualizer


def analyze_process(file_bytes, miner_type="alpha", top_n=None):
    try:
        # Optional: File size limit (5MB)
        if len(file_bytes) > 5 * 1024 * 1024:
            raise ValueError("Uploaded file is too large (limit: 5MB).")

        # Load CSV into DataFrame
        df = pd.read_csv(io.StringIO(file_bytes.decode("utf-8")))

        # Rename required columns
        column_map = {
            "case_id": "case:concept:name",
            "activity": "concept:name",
            "timestamp": "time:timestamp"
        }
        df.rename(columns=column_map, inplace=True)

        required_cols = {"case:concept:name", "concept:name", "time:timestamp"}
        if not required_cols.issubset(df.columns):
            raise ValueError(f"Missing required columns: {required_cols - set(df.columns)}")

        # Convert and sort timestamps
        df = dataframe_utils.convert_timestamp_columns_in_df(df)
        df.sort_values(by=["case:concept:name", "time:timestamp"], inplace=True)

        # Convert DataFrame to Event Log
        event_log = log_converter.apply(df, variant=log_converter.Variants.TO_EVENT_LOG)

        # Extract statistics
        activities = attributes_filter.get_attribute_values(event_log, "concept:name")
        variants = sorted(case_statistics.get_variant_statistics(event_log), key=lambda x: x["count"], reverse=True)

        # Optional: Limit top N variants
        if top_n is not None:
            try:
                top_n = int(top_n)
                variants = variants[:top_n]
            except ValueError:
                raise ValueError("Invalid top_n value. Must be an integer.")

        # Discover Petri net using selected miner
        if miner_type == "alpha":
            net, im, fm = alpha_miner.apply(event_log)
        elif miner_type == "heuristic":
            net, im, fm = heuristics_miner.apply(event_log)
        elif miner_type == "inductive":
            result = inductive_miner.apply(event_log)
            if isinstance(result, tuple):
                net, im, fm = result
            else:
                raise ValueError("Inductive miner did not return a Petri net model.")
        else:
            raise ValueError(f"Unsupported miner_type: {miner_type}")

        # Perform conformance checking
        conformance = check_conformance(event_log, net, im, fm)

        # Visualize Petri net
        gviz = pn_visualizer.apply(net, im, fm, parameters={"format": "png"})

        # Save image to static folder
        output_dir = "static/images"
        os.makedirs(output_dir, exist_ok=True)
        image_filename = f"petri_net_{uuid.uuid4().hex}.png"
        image_path = os.path.join(output_dir, image_filename)

        pn_visualizer.save(gviz, image_path)

        # Also return base64 version for UI
        with open(image_path, "rb") as f:
            image_base64 = base64.b64encode(f.read()).decode("utf-8")

        return activities, (net, im, fm), variants, image_base64, conformance, image_path

    except Exception as e:
        raise RuntimeError("Error analyzing process") from e
