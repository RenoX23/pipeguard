// All experimental data baked in — no network calls needed at presentation time

export const STREAMING_DATASETS = {
  "nyc_taxi": {
    "title": "NYC Taxi \u00b7 40-Batch Dynamic Stream",
    "anomalyWindow": [
      24,
      34
    ],
    "anomalyDesc": "70% null spike in trip_distance + NYE demand surge",
    "metric": "trip_distance",
    "threshold": 0.28,
    "data": [
      {
        "batch": 10,
        "is_anomalous": 0,
        "pg_score": 0.0647,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 11,
        "is_anomalous": 0,
        "pg_score": 0.1058,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 12,
        "is_anomalous": 0,
        "pg_score": 0.0999,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 13,
        "is_anomalous": 0,
        "pg_score": 0.1014,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 14,
        "is_anomalous": 0,
        "pg_score": 0.1226,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 15,
        "is_anomalous": 0,
        "pg_score": 0.108,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 16,
        "is_anomalous": 0,
        "pg_score": 0.1628,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 17,
        "is_anomalous": 0,
        "pg_score": 0.1085,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 18,
        "is_anomalous": 0,
        "pg_score": 0.1232,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 19,
        "is_anomalous": 0,
        "pg_score": 0.1617,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 20,
        "is_anomalous": 0,
        "pg_score": 0.1351,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 21,
        "is_anomalous": 0,
        "pg_score": 0.1377,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 22,
        "is_anomalous": 0,
        "pg_score": 0.1855,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 23,
        "is_anomalous": 0,
        "pg_score": 0.2675,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 24,
        "is_anomalous": 1,
        "pg_score": 0.2948,
        "pg_detected": 1,
        "ge_flag": 0,
        "note": "NYE demand surge"
      },
      {
        "batch": 25,
        "is_anomalous": 1,
        "pg_score": 0.4869,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 26,
        "is_anomalous": 1,
        "pg_score": 0.4766,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 27,
        "is_anomalous": 1,
        "pg_score": 0.4614,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 28,
        "is_anomalous": 1,
        "pg_score": 0.4564,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 29,
        "is_anomalous": 1,
        "pg_score": 0.4631,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 30,
        "is_anomalous": 1,
        "pg_score": 0.4488,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 31,
        "is_anomalous": 1,
        "pg_score": 0.4597,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 32,
        "is_anomalous": 1,
        "pg_score": 0.4355,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 33,
        "is_anomalous": 1,
        "pg_score": 0.4114,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 34,
        "is_anomalous": 1,
        "pg_score": 0.3988,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 35,
        "is_anomalous": 0,
        "pg_score": 0.1894,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 36,
        "is_anomalous": 0,
        "pg_score": 0.2134,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 37,
        "is_anomalous": 0,
        "pg_score": 0.2021,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 38,
        "is_anomalous": 0,
        "pg_score": 0.199,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 39,
        "is_anomalous": 0,
        "pg_score": 0.2183,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 40,
        "is_anomalous": 0,
        "pg_score": 0.2013,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 41,
        "is_anomalous": 0,
        "pg_score": 0.2105,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 42,
        "is_anomalous": 0,
        "pg_score": 0.2162,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 43,
        "is_anomalous": 0,
        "pg_score": 0.2194,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 44,
        "is_anomalous": 0,
        "pg_score": 0.2242,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 45,
        "is_anomalous": 0,
        "pg_score": 0.243,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 46,
        "is_anomalous": 0,
        "pg_score": 0.2204,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 47,
        "is_anomalous": 0,
        "pg_score": 0.2101,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 48,
        "is_anomalous": 0,
        "pg_score": 0.2196,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 49,
        "is_anomalous": 0,
        "pg_score": 0.2207,
        "pg_detected": 0,
        "ge_flag": 0
      }
    ]
  },
  "credit_card": {
    "title": "Credit Card Fraud \u00b7 40-Batch Transaction Stream",
    "anomalyWindow": [
      22,
      32
    ],
    "anomalyDesc": "Coordinated fraud spike (high Amount & PCA drift)",
    "metric": "Amount / PCA features",
    "threshold": 0.28,
    "data": [
      {
        "batch": 10,
        "is_anomalous": 0,
        "pg_score": 0.2059,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 11,
        "is_anomalous": 0,
        "pg_score": 0.208,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 12,
        "is_anomalous": 0,
        "pg_score": 0.2272,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 13,
        "is_anomalous": 0,
        "pg_score": 0.2093,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 14,
        "is_anomalous": 0,
        "pg_score": 0.2569,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 15,
        "is_anomalous": 0,
        "pg_score": 0.2051,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 16,
        "is_anomalous": 0,
        "pg_score": 0.235,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 17,
        "is_anomalous": 0,
        "pg_score": 0.2227,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 18,
        "is_anomalous": 0,
        "pg_score": 0.2539,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 19,
        "is_anomalous": 0,
        "pg_score": 0.2124,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 20,
        "is_anomalous": 0,
        "pg_score": 0.223,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 21,
        "is_anomalous": 0,
        "pg_score": 0.2228,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 22,
        "is_anomalous": 1,
        "pg_score": 0.4419,
        "pg_detected": 1,
        "ge_flag": 0,
        "note": "Fraud cluster burst"
      },
      {
        "batch": 23,
        "is_anomalous": 1,
        "pg_score": 0.4285,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 24,
        "is_anomalous": 1,
        "pg_score": 0.4524,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 25,
        "is_anomalous": 1,
        "pg_score": 0.4332,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 26,
        "is_anomalous": 1,
        "pg_score": 0.4613,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 27,
        "is_anomalous": 1,
        "pg_score": 0.4322,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 28,
        "is_anomalous": 1,
        "pg_score": 0.4458,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 29,
        "is_anomalous": 1,
        "pg_score": 0.4531,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 30,
        "is_anomalous": 1,
        "pg_score": 0.4782,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 31,
        "is_anomalous": 1,
        "pg_score": 0.4335,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 32,
        "is_anomalous": 1,
        "pg_score": 0.4362,
        "pg_detected": 1,
        "ge_flag": 0
      },
      {
        "batch": 33,
        "is_anomalous": 0,
        "pg_score": 0.2502,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 34,
        "is_anomalous": 0,
        "pg_score": 0.2041,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 35,
        "is_anomalous": 0,
        "pg_score": 0.2575,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 36,
        "is_anomalous": 0,
        "pg_score": 0.2372,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 37,
        "is_anomalous": 0,
        "pg_score": 0.2187,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 38,
        "is_anomalous": 0,
        "pg_score": 0.2531,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 39,
        "is_anomalous": 0,
        "pg_score": 0.2489,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 40,
        "is_anomalous": 0,
        "pg_score": 0.2234,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 41,
        "is_anomalous": 0,
        "pg_score": 0.2509,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 42,
        "is_anomalous": 0,
        "pg_score": 0.2152,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 43,
        "is_anomalous": 0,
        "pg_score": 0.2393,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 44,
        "is_anomalous": 0,
        "pg_score": 0.2344,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 45,
        "is_anomalous": 0,
        "pg_score": 0.2514,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 46,
        "is_anomalous": 0,
        "pg_score": 0.2217,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 47,
        "is_anomalous": 0,
        "pg_score": 0.2267,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 48,
        "is_anomalous": 0,
        "pg_score": 0.249,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 49,
        "is_anomalous": 0,
        "pg_score": 0.2336,
        "pg_detected": 0,
        "ge_flag": 0
      }
    ]
  },
  "smd": {
    "title": "SMD Telemetry \u00b7 40-Batch Multi-Sensor Stream",
    "anomalyWindow": [
      20,
      31
    ],
    "anomalyDesc": "Telemetry sensor drift & memory leak (38 metrics)",
    "metric": "CPU / Memory metrics",
    "threshold": 0.28,
    "data": [
      {
        "batch": 10,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 11,
        "is_anomalous": 0,
        "pg_score": 0.26,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 12,
        "is_anomalous": 0,
        "pg_score": 0.2617,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 13,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 14,
        "is_anomalous": 0,
        "pg_score": 0.2509,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 15,
        "is_anomalous": 0,
        "pg_score": 0.2618,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 16,
        "is_anomalous": 0,
        "pg_score": 0.2442,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 17,
        "is_anomalous": 0,
        "pg_score": 0.2236,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 18,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 19,
        "is_anomalous": 0,
        "pg_score": 0.2326,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 20,
        "is_anomalous": 1,
        "pg_score": 0.4974,
        "pg_detected": 1,
        "ge_flag": 1,
        "note": "Multi-metric sensor drift"
      },
      {
        "batch": 21,
        "is_anomalous": 1,
        "pg_score": 0.5026,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 22,
        "is_anomalous": 1,
        "pg_score": 0.4885,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 23,
        "is_anomalous": 1,
        "pg_score": 0.4617,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 24,
        "is_anomalous": 1,
        "pg_score": 0.4708,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 25,
        "is_anomalous": 1,
        "pg_score": 0.4738,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 26,
        "is_anomalous": 1,
        "pg_score": 0.4563,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 27,
        "is_anomalous": 1,
        "pg_score": 0.4774,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 28,
        "is_anomalous": 1,
        "pg_score": 0.4838,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 29,
        "is_anomalous": 1,
        "pg_score": 0.4708,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 30,
        "is_anomalous": 1,
        "pg_score": 0.4627,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 31,
        "is_anomalous": 1,
        "pg_score": 0.4571,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 32,
        "is_anomalous": 0,
        "pg_score": 0.2594,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 33,
        "is_anomalous": 0,
        "pg_score": 0.2225,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 34,
        "is_anomalous": 0,
        "pg_score": 0.2428,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 35,
        "is_anomalous": 0,
        "pg_score": 0.2354,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 36,
        "is_anomalous": 0,
        "pg_score": 0.2536,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 37,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 38,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 39,
        "is_anomalous": 0,
        "pg_score": 0.26,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 40,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 41,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 42,
        "is_anomalous": 0,
        "pg_score": 0.2595,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 43,
        "is_anomalous": 0,
        "pg_score": 0.2357,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 44,
        "is_anomalous": 0,
        "pg_score": 0.2507,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 45,
        "is_anomalous": 0,
        "pg_score": 0.2324,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 46,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 47,
        "is_anomalous": 0,
        "pg_score": 0.2484,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 48,
        "is_anomalous": 0,
        "pg_score": 0.262,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 49,
        "is_anomalous": 0,
        "pg_score": 0.2243,
        "pg_detected": 0,
        "ge_flag": 0
      }
    ]
  },
  "uci_census": {
    "title": "UCI Census \u00b7 40-Batch Demographics Stream",
    "anomalyWindow": [
      18,
      28
    ],
    "anomalyDesc": "Demographic schema corruption & null injection",
    "metric": "capital-gain / age",
    "threshold": 0.28,
    "data": [
      {
        "batch": 10,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 11,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 12,
        "is_anomalous": 0,
        "pg_score": 0.0486,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 13,
        "is_anomalous": 0,
        "pg_score": 0.0543,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 14,
        "is_anomalous": 0,
        "pg_score": 0.0495,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 15,
        "is_anomalous": 0,
        "pg_score": 0.0593,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 16,
        "is_anomalous": 0,
        "pg_score": 0.0584,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 17,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 18,
        "is_anomalous": 1,
        "pg_score": 0.285,
        "pg_detected": 1,
        "ge_flag": 1,
        "note": "Demographic null injection"
      },
      {
        "batch": 19,
        "is_anomalous": 1,
        "pg_score": 0.3011,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 20,
        "is_anomalous": 1,
        "pg_score": 0.2865,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 21,
        "is_anomalous": 1,
        "pg_score": 0.3054,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 22,
        "is_anomalous": 1,
        "pg_score": 0.2821,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 23,
        "is_anomalous": 1,
        "pg_score": 0.3111,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 24,
        "is_anomalous": 1,
        "pg_score": 0.2856,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 25,
        "is_anomalous": 1,
        "pg_score": 0.3198,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 26,
        "is_anomalous": 1,
        "pg_score": 0.3038,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 27,
        "is_anomalous": 1,
        "pg_score": 0.3358,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 28,
        "is_anomalous": 1,
        "pg_score": 0.296,
        "pg_detected": 1,
        "ge_flag": 1
      },
      {
        "batch": 29,
        "is_anomalous": 0,
        "pg_score": 0.0616,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 30,
        "is_anomalous": 0,
        "pg_score": 0.0782,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 31,
        "is_anomalous": 0,
        "pg_score": 0.0533,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 32,
        "is_anomalous": 0,
        "pg_score": 0.0541,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 33,
        "is_anomalous": 0,
        "pg_score": 0.0715,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 34,
        "is_anomalous": 0,
        "pg_score": 0.0914,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 35,
        "is_anomalous": 0,
        "pg_score": 0.0862,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 36,
        "is_anomalous": 0,
        "pg_score": 0.0583,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 37,
        "is_anomalous": 0,
        "pg_score": 0.0763,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 38,
        "is_anomalous": 0,
        "pg_score": 0.0739,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 39,
        "is_anomalous": 0,
        "pg_score": 0.0555,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 40,
        "is_anomalous": 0,
        "pg_score": 0.0473,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 41,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 42,
        "is_anomalous": 0,
        "pg_score": 0.0859,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 43,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 44,
        "is_anomalous": 0,
        "pg_score": 0.0643,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 45,
        "is_anomalous": 0,
        "pg_score": 0.0655,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 46,
        "is_anomalous": 0,
        "pg_score": 0.045,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 47,
        "is_anomalous": 0,
        "pg_score": 0.0726,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 48,
        "is_anomalous": 0,
        "pg_score": 0.0881,
        "pg_detected": 0,
        "ge_flag": 0
      },
      {
        "batch": 49,
        "is_anomalous": 0,
        "pg_score": 0.0798,
        "pg_detected": 0,
        "ge_flag": 0
      }
    ]
  }
};

export const STREAMING_DATA = STREAMING_DATASETS.nyc_taxi.data;

export const DATASETS = {
  nyc_taxi: {
    label: 'NYC Taxi (Jan 2023)',
    icon: '🚕',
    rows: '3,060,000',
    columns: 19,
    description: 'Trip records with pickup/dropoff times, distance, fare amounts, and passenger counts.',
    anomaly_type: 'Null spike (trip_distance)',
    streaming_col: 'trip_distance',
    pg_score_clean: 0.1125,
    pg_score_anom: 0.3316,
    pg_dr: 1.00,
    pg_fpr: 0.00,
    ge_dr: 1.00,
    ge_fpr: 0.00,
    stage1: { structural_score: 0.60, null_violations: 1, schema_violations: 0, format_violations: 0 },
    stage2: { if_score: 0.2044, ks_psi_score: 0.0625, adwin_score: 1.0, composite: 0.3316 },
    tier: 'review',
    batches: 3060,
    ref_rows: 10000,
  },
  credit_card: {
    label: 'Credit Card Fraud',
    icon: '💳',
    rows: '284,807',
    columns: 31,
    description: 'European cardholder transactions with PCA-transformed features and real fraud labels.',
    anomaly_type: 'Distribution shift (Amount)',
    streaming_col: 'Amount',
    pg_score_clean: 0.2378,
    pg_score_anom: 0.4484,
    pg_dr: 1.00,
    pg_fpr: 0.00,
    ge_dr: 0.00,
    ge_fpr: 0.00,
    stage1: { structural_score: 0.0, null_violations: 0, schema_violations: 0, format_violations: 0 },
    stage2: { if_score: 0.1467, ks_psi_score: 0.0968, adwin_score: 0.0, composite: 0.4484 },
    tier: 'review',
    batches: 284,
    ref_rows: 10000,
  },
  smd: {
    label: 'Server Machine Dataset',
    icon: '🖥️',
    rows: '708,405',
    columns: 38,
    description: '28 server machines × 38 metrics collected at 1-minute intervals with real anomaly labels.',
    anomaly_type: 'Multivariate sensor drift',
    streaming_col: 'metric_0',
    pg_score_clean: 0.2567,
    pg_score_anom: 0.4723,
    pg_dr: 1.00,
    pg_fpr: 0.00,
    ge_dr: 1.00,
    ge_fpr: 0.00,
    stage1: { structural_score: 0.0, null_violations: 0, schema_violations: 0, format_violations: 0 },
    stage2: { if_score: 0.3132, ks_psi_score: 0.0789, adwin_score: 1.0, composite: 0.4723 },
    tier: 'review',
    batches: 708,
    ref_rows: 10000,
  },
  uci_census: {
    label: 'UCI Adult / Census',
    icon: '📊',
    rows: '32,561',
    columns: 15,
    description: 'Census tabular data with demographics and income labels for schema/null injection testing.',
    anomaly_type: 'Null spike (column 0)',
    streaming_col: 'age',
    pg_score_clean: 0.0682,
    pg_score_anom: 0.3016,
    pg_dr: 1.00,
    pg_fpr: 0.00,
    ge_dr: 1.00,
    ge_fpr: 0.00,
    stage1: { structural_score: 0.60, null_violations: 1, schema_violations: 0, format_violations: 0 },
    stage2: { if_score: 0.2618, ks_psi_score: 0.1667, adwin_score: 0.0, composite: 0.3016 },
    tier: 'clean',
    batches: 32,
    ref_rows: 10000,
  },
};

export const ABLATION_SUMMARY = [
  { config: 'Stage 1 Only',    null_dr: 1.00, shift_dr: 0.00, mixed_dr: 1.00, fpr: 0.00 },
  { config: 'IF Only',         null_dr: 0.25, shift_dr: 0.50, mixed_dr: 0.50, fpr: 0.25 },
  { config: 'KS-PSI Only',     null_dr: 0.00, shift_dr: 0.00, mixed_dr: 0.00, fpr: 0.00 },
  { config: 'No Structural',   null_dr: 0.25, shift_dr: 0.25, mixed_dr: 0.50, fpr: 0.00 },
  { config: 'Full PipeGuard',  null_dr: 1.00, shift_dr: 0.75, mixed_dr: 1.00, fpr: 0.00 },
];

export const COMPOSITE_WEIGHTS = {
  structural: 0.35,
  isolation_forest: 0.35,
  ks_psi: 0.20,
  adwin: 0.10,
};

export const DETECTION_THRESHOLD = 0.28;

export const TIER_CONFIG = {
  clean:     { label: 'CLEAN',     color: '#22c55e', bg: '#052e16', threshold: [0, 0.40] },
  review:    { label: 'REVIEW',    color: '#f59e0b', bg: '#292300', threshold: [0.40, 0.70] },
  high_risk: { label: 'HIGH RISK', color: '#ef4444', bg: '#2d0505', threshold: [0.70, 1.00] },
};
