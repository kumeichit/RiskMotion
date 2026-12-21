# Research plan / 研究計画

## Question / 研究の問い

Can a world model reproduce the change in collision frequency when only braking onset changes? Start with a lead vehicle braking in one lane.

同一の初期状態から自車の制動開始だけを変え、世界モデルが追突頻度の差を再現できるか検証する。

| Stage | Deliverable / 成果物 | Evaluation / 評価 |
| --- | --- | --- |
| 1 | Ego motion / 自車速度・方向 | Speed MAE in m/s, circular direction error while moving, coverage |
| 2 | Road users / 種類・個体ID・軌跡 | Class accuracy, ID switches, velocity error in m/s |
| 3 | Forecast / 未来状態 | Position error at 1, 2 and 3 seconds vs constant velocity |
| 4 | Braking intervention / 反実仮想比較 | Brier score and absolute error in paired risk differences |

## Proposed protocol / 実験案

- Compare MapAnything and OccAny+ on identical timestamped clips. Hold out entire drives before sampling windows. Use no future frames at a prediction cutoff. Never rescale predictions with test telemetry.
- 同一走行の映像が学習用と評価用に混在しないように分割する。停止、直進、旋回別に誤差と推定不能率を示す。停止時の方向は評価しない。
- In simulation, pair the same initial scene and random seed with reference braking and braking delayed by 0.5 s. Hold braking strength fixed. Allow other actors to react. Repeat across seeds and report uncertainty by scene.
- 3秒以内の接触を衝突と定義し、遅延時の衝突確率から基準時の確率を引く。操作条件なしの予測器とも比較する。基準操作で残ったリスクにも操作の影響が含まれるため、環境要因と断定しない。

These horizons and delays are proposed experimental settings. No real-world safety thresholds have been established.
