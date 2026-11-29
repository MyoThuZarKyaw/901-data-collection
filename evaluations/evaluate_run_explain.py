#!/usr/bin/env python3
# Shebang line: tells the operating system to execute this file using the Python 3 interpreter in your active environment
"""evaluate_run.py.

Automated Comparative Evaluator for Master Thesis
Calculates: MTTD, JMeter Client Metrics, Upstream Thread Pressure, Overhead.
"""

# Import datetime class to convert human-readable date/time strings into Unix epoch timestamps (seconds)
from datetime import datetime

# Import json library to parse JSON responses returned from the Prometheus REST API
import json

# Import sys module to access system-specific parameters and exit commands if needed
import sys

# Import NumPy library for statistical computations, specifically for calculating 95th percentile latency
import numpy as np

# Import Pandas library to load, filter, and aggregate tabular JMeter CSV/JTL logs
import pandas as pd

# Import Requests library to send HTTP GET queries to the Prometheus REST API
import requests

# Define the base URL where the Prometheus server is reachable
PROMETHEUS_URL = "http://localhost:9090"


# Define a helper function to query Prometheus for a single instant metric at a specific second
def query_prometheus(query: str, time_sec: float):
    # Wrap the network call in a try-except block to gracefully handle potential connection drops
    try:
        # Perform an HTTP GET request to the Prometheus instant query API endpoint
        r = requests.get(
            # Target endpoint for instant PromQL queries
            f"{PROMETHEUS_URL}/api/v1/query",
            # Pass the PromQL query string and evaluation timestamp as URL parameters
            params={"query": query, "time": time_sec},
            # Abort request if Prometheus does not respond within 5 seconds
            timeout=5,
        )
        # Parse the JSON response body into a Python dictionary
        data = r.json()
        # Verify that Prometheus reported success, returned at least one result series, and contains a value
        if (
            data["status"] == "success"
            and len(data["data"]["result"]) > 0
            and "value" in data["data"]["result"][0]
        ):
            # Prometheus instant values are structured as [timestamp, "string_value"]; cast the string value at index 1 to float
            return float(data["data"]["result"][0]["value"][1])
    # Catch any network, timeout, or parsing exceptions
    except Exception:
        # Silently ignore the error and proceed to the default return
        pass
    # Return None if the query failed or returned no data
    return None


# Define a helper function to query Prometheus for a range of data points across a time window
def query_prometheus_range(
    query: str, start_sec: float, end_sec: float, step: int = 1
):
    # Wrap the network call in a try-except block for resilience against connection errors
    try:
        # Perform an HTTP GET request to the Prometheus range query API endpoint
        r = requests.get(
            # Target endpoint for time-series range PromQL queries
            f"{PROMETHEUS_URL}/api/v1/query_range",
            # Provide the PromQL query, window start, window end, and sample resolution step
            params={
                "query": query,
                "start": start_sec,
                "end": end_sec,
                "step": f"{step}s",
            },
            # Abort request if Prometheus does not respond within 10 seconds
            timeout=10,
        )
        # Parse the JSON response payload into a Python dictionary
        data = r.json()
        # Check if Prometheus returned success and contains time-series values
        if data["status"] == "success" and len(data["data"]["result"]) > 0:
            # Extract the list of [timestamp, value] pairs from the first matching metric series
            values = data["data"]["result"][0]["values"]
            # Convert non-null string metric values to floats and return as a clean Python list
            return [float(v[1]) for v in values if v[1] is not None]
    # Catch any HTTP or JSON parsing exceptions
    except Exception:
        # Silently pass on failure
        pass
    # Return an empty list if Prometheus returns no data points or encounters an error
    return []


# Define a function to process and aggregate client-side metrics from JMeter log files (Answers Q1)
def analyze_jmeter(jtl_file: str, start_epoch_ms: int, end_epoch_ms: int):
    # Inform the user in console which file is currently being read
    print(f"[*] Parsing JMeter file: {jtl_file}...")
    # Load the JMeter CSV results file into a Pandas DataFrame
    df = pd.read_csv(jtl_file)

    # Verify that the timestamp column exists in the CSV
    if "timeStamp" in df.columns:
        # Filter rows so we only evaluate requests that started inside the active fault window (in milliseconds)
        df = df[
            (df["timeStamp"] >= start_epoch_ms)
            & (df["timeStamp"] <= end_epoch_ms)
        ]

    # Count the total number of requests sent by JMeter inside this window
    total_requests = len(df)
    # If no requests were found within this time slice, return an empty dictionary to avoid division by zero
    if total_requests == 0:
        # Return empty dictionary
        return {}

    # In JMeter CSV logs, the 'success' column is boolean True/False; filter for failed requests
    failed_df = df[df["success"] == False]
    # Count the total number of failed requests
    error_count = len(failed_df)
    # Calculate the error percentage relative to the total requests sent in the window
    error_rate = (error_count / total_requests) * 100.0

    # Extract the client-perceived round-trip response times in milliseconds
    latencies = df["elapsed"]
    # Compute the arithmetic mean latency across all requests
    mean_lat = latencies.mean()
    # Compute the 95th percentile latency (95% of user requests finished faster than this threshold)
    p95_lat = np.percentile(latencies, 95)
    # Extract the single worst-case maximum response time experienced by the client
    max_lat = latencies.max()

    # Count the occurrences of each HTTP response code among failed requests (e.g., 503 vs 504)
    code_counts = (
        failed_df["responseCode"].value_counts().to_dict()
        if error_count > 0
        else {}
    )

    # Return a structured dictionary of client performance metrics for Chapter 4 data tables
    return {
        # Total requests sent by client
        "total_requests": total_requests,
        # Total failed requests
        "error_count": error_count,
        # Percentage of requests that failed
        "error_rate": error_rate,
        # Average client response time in ms
        "mean_latency": mean_lat,
        # 95th percentile response time in ms
        "p95_latency": p95_lat,
        # Worst-case response time in ms
        "max_latency": max_lat,
        # Breakdown of HTTP error status codes
        "error_breakdown": code_counts,
    }


# Define a function to scan Prometheus and detect the exact second the Circuit Breaker transitioned to OPEN (Answers Q2)
def find_cb_trip_time(
    service_name: str, start_sec: float, end_sec: float, step: int = 1
):
    """Finds exact timestamp Resilience4j transitioned to state 1 (OPEN)."""
    # Construct PromQL query: Micrometer exports 1.0 when state="open", and 0.0 when closed or half-open
    query = f'otel_resilience4j_circuitbreaker_state{{application="{service_name}", state="open"}}'
    # Wrap in try-except block to handle network timeouts
    try:
        # Query Prometheus across the evaluation range with 1-second resolution step
        r = requests.get(
            # Range query endpoint
            f"{PROMETHEUS_URL}/api/v1/query_range",
            # PromQL query, start, end, and step parameters
            params={
                "query": query,
                "start": start_sec,
                "end": end_sec,
                "step": f"{step}s",
            },
            # Abort request if Prometheus does not respond within 10 seconds
            timeout=10,
        )
        # Parse the JSON response payload into a Python dictionary
        data = r.json()
        # Verify that Prometheus returned successful status and at least one series
        if data["status"] == "success" and len(data["data"]["result"]) > 0:
            # Iterate through each time-step tuple [timestamp, value]
            for v in data["data"]["result"][0]["values"]:
                # Extract the epoch timestamp and float value of the circuit breaker state
                timestamp, val = float(v[0]), float(v[1])
                # Check if the state metric equals 1.0 (indicating the Circuit Breaker transitioned to OPEN)
                if val == 1.0:
                    # Return the exact epoch timestamp of the first moment it tripped OPEN
                    return timestamp
    # Handle exceptions safely
    except Exception:
        # Silently pass on failure
        pass
    # Return None if the circuit breaker never entered OPEN state during this window
    return None


# Main execution function
def main():

    # Identifier name of the experiment scenario being evaluated
    exp_name = "FinalExp001"
    # Experimental condition being tested ("reactive" or "proactive")
    mode = "proactive"
    # Exact clock time when the high-latency chaos assault started
    inject_str = "2026-11-01 13:54:41"
    # Length of evaluation analysis window in seconds
    duration_sec = 120
    # Relative path to the JMeter CSV results file for this run
    jtl_file = "./final-output/Proactive-FinalExp001-20261101-135001.csv"

    # Convert the human-readable fault injection time string into a Python datetime object
    t_inject_dt = datetime.strptime(inject_str, "%Y-%m-%d %H:%M:%S")
    # Convert datetime object into a Unix epoch timestamp in seconds (float) for Prometheus
    t_inject_sec = t_inject_dt.timestamp()
    # Compute the end of the evaluation window by adding the duration to the start timestamp
    t_end_sec = t_inject_sec + duration_sec

    # Print a formatted banner header in the terminal
    print(f"\n=======================================================")
    # Print which test condition is being analyzed in uppercase
    print(f"   EVALUATING {mode.upper()} EXPERIMENT RUN")
    # Print separator line
    print(f"=======================================================")
    # Print human-readable and epoch start time of the injected fault
    print(f"Fault Injected At : {inject_str} ({int(t_inject_sec)})")
    # Print length of evaluation window and closing timestamp
    print(f"Evaluation Window : {duration_sec}s (until {int(t_end_sec)})")

    # --- 1. Evaluate Research Question 2: Detection Speed (MTTD) ---
    # Query Prometheus for the exact second the circuit breaker tripped on order_service
    cb_trip_time = find_cb_trip_time(
        "order_service", t_inject_sec, t_end_sec, step=1
    )
    # Check if a trip timestamp was found
    if cb_trip_time:
        # Calculate MTTD: subtract fault injection timestamp from the circuit breaker trip timestamp
        mttd = cb_trip_time - t_inject_sec
        # Convert the epoch trip timestamp back into a readable clock string
        trip_str = datetime.fromtimestamp(cb_trip_time).strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        # Print header for Research Question 2
        print(f"\n[Q2: Detection Speed]")
        # Print exact clock time the circuit breaker tripped to OPEN
        print(f" - Circuit Breaker OPEN at: {trip_str}")
        # Print MTTD formatted to two decimal places
        print(f" - MTTD (Mean Time to Detect / Trip): {mttd:.2f} seconds")
    # If the circuit breaker never tripped to OPEN
    else:
        # Set mttd variable to None
        mttd = None
        # Print header for Research Question 2
        print(f"\n[Q2: Detection Speed]")
        # Warn the user that no OPEN transition was recorded within the evaluation window
        print(f" - Circuit Breaker: Did NOT trip to OPEN in window")

    # --- 2. Evaluate Research Question 1: Client Failure Impact ---
    # Parse JMeter CSV by converting injection window bounds from seconds to milliseconds (* 1000)
    jmeter_res = analyze_jmeter(
        jtl_file, int(t_inject_sec * 1000), int(t_end_sec * 1000)
    )
    # Print header for Research Question 1
    print(f"\n[Q1: Client Failure Impact]")
    # Check if JMeter results dictionary contains data
    if jmeter_res:
        # Print total number of HTTP requests submitted by the client
        print(f" - Total Requests Sent   : {jmeter_res['total_requests']}")
        # Print count and percentage of failed client requests
        print(
            f" - Failed Requests        : {jmeter_res['error_count']} ({jmeter_res['error_rate']:.2f}%)"
        )
        # Print average client response time in milliseconds
        print(f" - Mean Client Latency   : {jmeter_res['mean_latency']:.2f} ms")
        # Print 95th percentile client response time in milliseconds
        print(f" - P95 Client Latency    : {jmeter_res['p95_latency']:.2f} ms")
        # Print maximum client response time in milliseconds
        print(f" - Max Client Latency    : {jmeter_res['max_latency']:.2f} ms")
        # Print breakdown of HTTP status codes returned (e.g., HTTP 503 vs 504)
        print(f" - Error Code Breakdown  : {jmeter_res['error_breakdown']}")

    # --- 3. Evaluate Research Question 3: Cascading Failure Prevention ---
    # Query Prometheus range for active concurrent requests inside order_service during the fault
    order_active = query_prometheus_range(
        'sum(otel_http_server_requests_active_milliseconds_count{application="order_service"})',
        t_inject_sec,
        t_end_sec,
    )
    # Query Prometheus range for live JVM threads running inside order_service during the fault
    order_threads = query_prometheus_range(
        'sum(otel_jvm_threads_live{application="order_service"})',
        t_inject_sec,
        t_end_sec,
    )
    # Query Prometheus range for active concurrent requests running inside the API Gateway
    gw_active = query_prometheus_range(
        'sum(otel_http_server_requests_active_milliseconds_count{application="gateway"})',
        t_inject_sec,
        t_end_sec,
    )

    # Find the peak (maximum) in-flight concurrent requests on order_service; default to 0 if empty
    peak_order_active = max(order_active) if order_active else 0
    # Find the peak (maximum) JVM threads utilized by order_service; default to 0 if empty
    peak_order_threads = max(order_threads) if order_threads else 0
    # Find the peak (maximum) in-flight concurrent requests on the Gateway; default to 0 if empty
    peak_gw_active = max(gw_active) if gw_active else 0

    # Print header for Research Question 3
    print(f"\n[Q3: Cascading Failure Prevention]")
    # Print peak in-flight requests on order-service (evaluates upstream request congestion)
    print(
        f" - Order Service Peak Active Requests : {peak_order_active} concurrent"
    )
    # Print peak JVM threads on order-service (evaluates thread exhaustion risk)
    print(f" - Order Service Peak Live Threads     : {peak_order_threads}")
    # Print peak in-flight requests on the API Gateway (evaluates edge perimeter congestion)
    print(
        f" - Gateway Peak Active Requests        : {peak_gw_active} concurrent"
    )

    # Print closing boundary line in terminal output
    print(f"\n=======================================================\n")


# Python idiom: ensures main() executes only when this file is run directly from the command line
if __name__ == "__main__":
    # Call the main evaluation function
    main()