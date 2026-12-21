# RiskMotion

[日本語](README.ja.md) · [Research plan](docs/research/plan.md) · [Data contract](docs/lld/state.md) · [Sources](docs/references/README.md)

**How much does a delay in braking change the predicted risk of a rear-end collision?** RiskMotion studies this question using monocular dashcam video and counterfactual world models.

## First experiment

Estimate ego speed and travel direction from timestamped camera positions. Compare the estimates against held-out telemetry. Later stages will track nearby road users, predict their motion and compare braking scenarios.

This starter implements **position-to-velocity conversion** with synthetic data. Video inference, object tracking and risk prediction remain planned. No weights, footage or performance claims are included.

## Run the example

Use Python 3.10 or later from the repository root. The example needs only the standard library.

```sh
python examples/ego_motion.py
python -m unittest discover -s tests -v
```

The first interval covers 1.2 m in 0.1 s. Expect 12 m/s (43.2 km/h) along the initial forward axis. The second interval turns right. See the [implementation notes](docs/hld/pipeline.md) for coordinate conventions and limitations.

## Research boundaries

This is an offline research prototype. Do not use it for vehicle control, driver warnings or assigning fault. Treat changes in predicted risk as model estimates. Video alone cannot establish a driver's intent.

## Participation and data

External pull requests and code contributions are closed. See [data handling](data/README.md) and [security](SECURITY.md). No open-source license has been selected. Referenced projects retain their own license terms.
